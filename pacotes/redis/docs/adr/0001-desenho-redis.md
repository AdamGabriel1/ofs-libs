# ADR 0001: Desenho do cliente Redis (RESP2) em OFS

- Status: aceita e implementada (T03; código em `lib/`, suíte em `tests/`; ver seção 10)
- Data: 2026-12-04
- Escopo: pasta `ofs-fase4/redis/`

## 1. Contexto

A fase 4 precisa de um cliente Redis escrito em OFS, seguindo o padrão do módulo `websocket/`
(`lib/ws_frame.ofs`, `tests/servidor_eco.ofs`, `tests/run.sh`). Restrições do ambiente:

- Redis e valkey não estão instalados nesta máquina. Os testes usam um servidor falso escrito em
  OFS, com respostas roteirizadas, na mesma linha do `servidor_eco.ofs`.
- O cliente precisa de prazo absoluto por comando, envio sem SIGPIPE e leitura de bytes binários.
- O protocolo é RESP2 (a versão padrão do Redis e do valkey para clientes sem `HELLO 3`).

### 1.1 Verificação dos fatos da T01

Cada fato foi conferido no código antes de virar decisão. Divergências estão marcadas.

| Fato | Situação | Evidência |
|---|---|---|
| `net.tcp_connect_host` aplica timeout de 15 s | Confirmado, com ressalva | `Obsidian-Fault-Script/ofs/stdlib/net.ofs:92` (`timeout_s = 15`), aplicado por `set_timeout` em `:111` (`tcp_connect`) e `:174` (dentro de `tcp_connect_host`, que começa em `:141`). É `SO_RCVTIMEO`/`SO_SNDTIMEO` por operação, não prazo total. `getaddrinfo` (`:150`) não tem limite. |
| Prazo absoluto via `sock.mono_ms` (padrão `ws_recv_ate`) | Confirmado | `websocket/lib/ws_frame.ofs:86-100`. `sock` vem de `ofsweb/lib/ofsweb_sock.ofs` (não de `Obsidian-Fault-Script`). |
| `ws_send_raw_bytes` com `MSG_NOSIGNAL` (16384) | Confirmado | `websocket/lib/ws_frame.ofs:114-125` e `ws_msg_nosignal()` em `:110-112`. `net.tcp_send` usa flag `0` (`net.ofs:129`). |
| `strbuf.append` trunca no NUL | Confirmado | `Obsidian-Fault-Script/ofs/stdlib/strbuf.ofs:62-70` usa `ofs_str_len(s)`, que é baseado em NUL. |
| Não existe append de bytes | Confirmado | `strbuf` tem `append` (texto) e `append_char` (um byte, `:74`). |
| `catch` não captura erro de vein chamada | Não confirmado literalmente | `LANGUAGE_REFERENCE.md:930-946` diz que `throw` sai dos blocos do próprio `tremor`. A regra sobre veins chamadas não aparece no trecho lido. A decisão (retorno de status) vale de qualquer forma. |
| Portas 19601-19699 livres | Confirmado | As portas usadas em `websocket/tests` são 19101-19214, 19201-19214, 19301, 19399, 19401-19406, 19501-19502. Nenhuma colide com 19601-19699. |
| Validação por análise do pcombinator | Não encontrada | Não existe pasta `pcombinator` em `/run/media/adam/592f3728-1b7e-476d-82a9-e616e7eb13c8/Projetos/`. A recursão de `monolith` fica como não validada (seção 6). |
| Pasta `redis/` | Não existia | Criada em `ofs-fase4/redis/docs/adr/`. |

Fatos novos achados na verificação, que mudam o desenho:

1. `ofsweb_sock.ofs` tem `set_recv_timeout`, `mono_ms`, `recv_into`, `send_all`, `tcp_listen`,
   `tcp_accept` e `tcp_close`. Não tem conexão de cliente (`connect`) nem `set_send_timeout` próprio.
   `set_recv_timeout` ajusta também `SO_SNDTIMEO` (ver README, seção Prazo), então o envio tem
   limite por operação com granularidade de 1 s, aplicado com o restante do prazo do comando.
   A conexão usa `net.tcp_connect_host` (Obsidian), que tem o limite de 15 s por operação.
2. `SO_RCVTIMEO` tem granularidade de 1 s (comentário em `ws_recv_ate`). O prazo em milissegundos
   de cada `recv` tem precisão de até 1 s.
3. Cada `ws_recv_ate` faz duas chamadas de sistema por `recv` (`setsockopt` mais `recv`). Isso
   reforça a decisão de leitura em bloco (seção 3).

## 2. Decisões

### D1. Escopo da v1

Incluído:

- Conexão TCP ao servidor, com `redis_conectar` e `redis_fechar`.
- Comando genérico: envia um array de argumentos binários e lê uma resposta RESP2 tipada.
- Wrappers finos `AUTH` (senha) e `SELECT` (banco), feitos em cima do comando genérico.
- Limites de bulk e de array configuráveis (D4).
- Prazo absoluto por comando (D6).

Excluído na v1 (fica para depois, sem mudar a API pública):

- Pool de conexões.
- RESP3 e `HELLO`.
- Pub/Sub (exige leitura contínua, não cabe no modelo requisição/resposta).
- TLS e autenticação por ACL além de `AUTH usuario senha` feito pelo comando genérico.
- Pipelining (D5).

Confirmação: o corte proposto pelo pedido é aceito sem mudança.

### D2. Tipos de resposta

Um único `monolith` com campo de tipo, em vez de uma hierarquia:

```
monolith RedisReply {
    tipo: stone
    status: stone
    texto: obsidian
    bytes: *stone
    len: stone
    itens: Array<RedisReply>
}
```

- `tipo`: uma de seis constantes (simples, erro, inteiro, bulk, nulo, array).
- `status`: `0` quando a resposta foi lida de forma consistente (inclusive `-ERR` do servidor).
  `-1` quando houve falha de transporte ou de protocolo. Nesse caso a conexão é marcada como
  quebrada e as chamadas seguintes devolvem `-1` sem tentar ler.
- `texto`: conteúdo de simples e erro (`+` e `-`). Não tem NUL pelo protocolo.
- `bytes`/`len`: conteúdo de bulk (`$`), com comprimento explícito. Pode ter NUL e CRLF.
- `itens`: elementos de array (`*`). Array aninhado é recursivo.

Recursão: a v1 aceita array aninhado, com profundidade limitada (D4). A recursão do campo
`itens` dentro do próprio `monolith` não está validada (seção 6). Plano B se a validação falhar:
guardar os elementos em um `Array<RedisReply>` plano, com índice de pai, ou limitar a profundidade
a 1 (sem array dentro de array) na v1.

Propriedade de posse: `bytes` vem de `ofs_alloc` e é dono da resposta. A liberação é
`redis_liberar(r)`, que percorre `itens` de forma recursiva. `texto` é `obsidian` (imutável), então
não precisa de liberação.

### D3. Parser RESP: leitura em bloco com buffer próprio

Decisão: a conexão tem um buffer de leitura próprio (`buf`, `buf_ini`, `buf_fim`, `buf_cap`). Cada
chamada de `recv` pega até 4096 bytes. A linha (`+`, `-`, `:`, `$`, `*`) é procurada no buffer, e os
bytes de bulk são copiados do buffer para o destino.

Justificativa com números:

- Ler uma linha byte a byte, com `recv` de 1 byte, custa um `recv` por byte. Um bulk de 8 MiB
  (limite padrão, D4) custaria cerca de 8 milhões de chamadas. Como `ws_recv_ate` também faz um
  `setsockopt` antes de cada `recv`, o custo por byte seria de duas chamadas de sistema.
- Com bloco de 4096 bytes, o mesmo bulk custa cerca de 2048 `recv` e 2048 `setsockopt`.
- O buffer é por conexão, então não há compartilhamento entre comandos. Um comando que sobra bytes
  (resposta seguinte já chegou) deixa os bytes no buffer para o próximo comando.

Custo: o buffer de conexão ocupa 4096 bytes mais o que for necessário para linhas. Linha de
protocolo (`+`, `-`, `:`, `$`, `*`) tem limite de tamanho (decisão: 64 KiB), e linha maior é erro de
protocolo.

### D4. Limites: bulk, array e profundidade

Limites num `monolith` que a conexão recebe na criação:

```
monolith RedisLimites {
    max_bulk: stone
    max_items: stone
    max_depth: stone
    prazo_ms: stone
}
```

Valores padrão (`redis_limites_padrao()`):

| Campo | Padrão | Teto absoluto | Motivo |
|---|---|---|---|
| `max_bulk` | 8 MiB (8388608) | 512 MiB | O Redis aceita 512 MB por padrão. O padrão da v1 é menor para não alocar em excesso por engano. Quem precisa de mais sobe o campo. |
| `max_items` | 65536 | 1048576 | Contagem de elementos por array. |
| `max_depth` | 8 | 32 | Profundidade de arrays aninhados. Evita pilha profunda na recursão. |
| `prazo_ms` | 5000 | sem teto (deve ser > 0) | Prazo absoluto de um comando comum. Comando bloqueante (`BLPOP` etc.) recebe prazo maior no próprio `RedisLimites` da chamada ou por comando. |
| `max_total` | 64 MiB (67108864) | sem teto (deve ser > 0) | Bytes alocados por resposta (bulk, simples e erro somados). Incluído na T03 após a revisão: limite agregado que `max_bulk` × `max_items` não cobria. |

Regras:

- O tamanho declarado de um bulk é verificado contra `max_bulk` antes de `ofs_alloc`. Acima do
  limite, a resposta é erro de protocolo e a conexão é marcada como quebrada (o restante do bulk
  não foi lido, então o fluxo está fora de sincronia).
- Contagem de array acima de `max_items` é erro, antes de qualquer alocação de `itens`.
- Profundidade acima de `max_depth` é erro.
- Comprimento negativo: só `$-1` e `*-1` são válidos (nulo). Qualquer outro negativo é erro de
  protocolo.
- Overflow: o comprimento é lido com no máximo 10 dígitos (`redis_numero`, `digs = 10`) e é
  comparado com `max_bulk` antes de qualquer soma ou alocação. Como `max_bulk` tem teto de 512 MiB,
  `N+1` e `N+2` (terminador e CRLF) não estouram. Inteiros (`:`) têm no máximo 18 dígitos.
- Total por resposta: `max_total` (padrão 64 MiB) soma os bytes alocados por bulk, simples e erro na
  resposta em curso (`c.usado`, zerado a cada comando). Cada alocação que compõe a resposta chama
  `redis_reserva` antes do `ofs_alloc`; excedido, a resposta é erro (status -1).
- Configuração: `redis_conectar` valida com `redis_limites_validos` antes de conectar. Tetos
  absolutos: `max_bulk` 512 MiB, `max_items` 1048576, `max_depth` 32. Negativos onde não cabem,
  `prazo_ms <= 0` e `max_total <= 0` são rejeitados.

Como configurar: o chamador monta o `RedisLimites` com `redis_limites_padrao()` e altera os
campos. Não há variável de ambiente na v1.

### D5. Pipelining: fica para depois

Decisão: não entra na v1.

Motivo: pipelining envia N comandos antes de ler as respostas. Se o cliente escreve sem ler, e o
servidor também escreve sem ler (porque a resposta ocupa o buffer do socket), os dois lados
bloqueiam. Esse é o deadlock a evitar. O caminho da v2 é escrever em lotes limitados (por exemplo
16 comandos ou 64 KiB) e ler as respostas de cada lote antes do próximo.

A API da v1 (`redis_comando`) não impede a v2: o pipeline seria `redis_comandos_lote`, com a mesma
`RedisReply`.

### D6. Prazo e envio

- Prazo absoluto por comando, com `sock.mono_ms()` e a mesma técnica de `ws_recv_ate`. Antes de
  cada `recv`, o prazo restante vira `set_recv_timeout` (arredondado para cima, granularidade de
  1 s, como já documentado no websocket).
- Envio: usa o padrão de `ws_send_raw_bytes` com `MSG_NOSIGNAL` (16384). `net.tcp_send` e
  `sock.send_all` não são usados porque não têm a flag.
- Prazo de envio: `sock.set_recv_timeout` ajusta `SO_RCVTIMEO` e `SO_SNDTIMEO` (ver
  `ofsweb_sock.ofs:22`), então `redis_enviar` aplica o prazo absoluto restante a cada `send`.
  `ofsweb_sock` não tem `set_send_timeout` próprio; o nome `set_recv_timeout` é mantido e documentado
  no README como ajuste dos dois campos.

Mesmo prazo para conexão: `net.tcp_connect_host` não tem prazo absoluto (ver R4).

### D7. Erros: retorno de status, sem `tremor`

Erros voltam pelo campo `status` (`RedisReply` e `RedisConn`), no mesmo estilo do `WsFrame.status`.
`throw`/`tremor`/`catch` não são usados no caminho de rede: o modelo de erro da linguagem não é
documentado como cobrindo veins chamadas, e o padrão do websocket já funciona sem ele.

## 3. Alternativas descartadas

| Alternativa | Por que foi descartada |
|---|---|
| `recv` de 1 byte por vez para ler linhas | Um syscall por byte, com `setsockopt` antes de cada um (D3). |
| Concatenar bulk com `strbuf.append` | Trunca no NUL e perde bytes binários (fato verificado). |
| `throw`/`catch` para erros de rede | Modelo de erro fora do padrão do websocket, com cobertura não documentada para veins chamadas. |
| Hierarquia de tipos (uma `monolith` por tipo de resposta) | Obriga a fazer `if` em tipo para tudo. Um `monolith` com `tipo` é mais simples de testar. |
| Pipelining já na v1 | Risco de deadlock sem uma estratégia de lote (D5). |
| Usar só `ofsweb_sock` para conectar | Não tem `connect` de cliente. Usar `net.tcp_connect_host` (Obsidian) para conectar. |
| Pool de conexões na v1 | Aumenta o escopo sem necessidade para o primeiro uso. |

## 4. Consequências

Positivas:

- Uma só API de resposta (`RedisReply`) para todos os comandos.
- Leitura em bloco reduz syscalls em ordens de grandeza para bulk grande.
- Limites antes de alocar evitam memória sem controle a partir de uma resposta do servidor.
- Os testes usam só OFS e um servidor falso. Não dependem de Redis instalado.

Negativas:

- O cliente depende de dois módulos de socket (`net` para conectar, `ofsweb_sock` para o resto).
  Isso é um acoplamento entre projetos, a ser documentado no README da pasta `redis/`.
- Sem `set_send_timeout`, o prazo de envio não é absoluto.
- Resposta de protocolo quebrada deixa a conexão inutilizável. O chamador precisa reconectar.

## 5. Riscos

| ID | Severidade | Risco | Mitigação |
|---|---|---|---|
| R1 | Alta | Bulk de tamanho arbitrário (um servidor malicioso ou um erro de protocolo declara 512 MiB ou mais). | Teto `max_bulk` verificado antes de `ofs_alloc`. Teste de rejeição com bulk acima do limite. |
| R2 | Alta | Array aninhado sem limite de profundidade ou contagem: pilha ou memória sem controle. | `max_depth` (padrão 8) e `max_items` (padrão 65536), verificados antes da alocação. |
| R3 | Alta | Vazamento em caminho de erro (bulk alocado e depois erro de protocolo). | `ofs_free` obrigatório em todos os retornos de erro. Teste de vazamento se a ferramenta existir. Ver também a liberação recursiva de `redis_liberar`. |
| R4 | Média | `getaddrinfo` dentro de `net.tcp_connect_host` não tem limite de tempo. Um DNS lento bloqueia a conexão além dos 15 s. | Aceito na v1 para hosts por IP. Para nome de host, documentar. Solução de longo prazo: resolver fora ou criar conexão com prazo próprio. |
| R5 | Média | Envio sem prazo próprio (`ofsweb_sock` não tem `set_send_timeout`). Só vale o `SO_SNDTIMEO` de 15 s. | Aceito. Teste com servidor falso que para de ler. Se o teste mostrar bloqueio maior que o prazo, abrir pedido de `set_send_timeout` no `ofsweb_sock`. |
| R6 | Média | Comandos bloqueantes (`BLPOP`, `BRPOP`, `WAIT`) passam do `prazo_ms` padrão de 5 s e são cortados no meio. A conexão fica fora de sincronia. | O chamador passa prazo maior. Quando o prazo estoura no meio de uma resposta, a conexão é marcada como quebrada. |
| R7 | Média | Precisão do prazo de 1 s por causa do `SO_RCVTIMEO`. | Documentado. Prazos abaixo de 1 s não são exatos. |
| R8 | Média | Recursão do campo `itens` dentro do próprio `monolith` não validada. | Plano B descrito em D2. Validar antes da implementação (seção 6). |
| R9 | Baixa | Resposta de simples ou erro com byte NUL (fora do protocolo, mas possível com servidor defeituoso). `texto` truncaria. | Verificar o NUL e tratar como erro de protocolo. |
| R10 | Baixa | Comando sem `prazo_ms` explícito usa o padrão, que pode não ser o certo para comandos lentos. | Documentar a lista de comandos que precisam de prazo maior. |

## 6. Assinaturas da API pública

Legenda: **validada** = a forma foi conferida contra código ou documentação existente.
**não validada** = forma proposta, a validar com o compilador OFS antes da implementação.

### 6.1 Tipos

```
monolith RedisLimites {
    max_bulk: stone
    max_items: stone
    max_depth: stone
    prazo_ms: stone
}
```
Validada (campos `stone` como em `WsFrame`).

```
monolith RedisArg {
    bytes: *stone
    len: stone
}
```
Validada (mesmo padrão de `WsFrame.payload: *stone` mais comprimento).

```
monolith RedisConn {
    fd: stone
    status: stone
    buf: *stone
    buf_ini: stone
    buf_fim: stone
    buf_cap: stone
    lim: RedisLimites
}
```
Validada no campo `lim` (campo que é outro `monolith`, `LANGUAGE_REFERENCE.md:618`). Os campos
`stone` seguem `WsFrame`.

```
monolith RedisReply {
    tipo: stone
    status: stone
    texto: obsidian
    bytes: *stone
    len: stone
    itens: Array<RedisReply>
}
```
Campos `stone`, `obsidian`, `*stone` e `Array<T>`: validada. Campo `itens` do tipo do próprio
`monolith` (recursão): **não validada** (seção 6.3, plano B em D2).

### 6.2 Funções públicas

| Assinatura OFS | Estado | Observação |
|---|---|---|
| `vein redis_limites_padrao() -> RedisLimites` | Validada na forma | Retorno de `monolith` é usado por `ws_frame_read_ate` (`ws_frame.ofs:160` e seguintes). Corpo não escrito. |
| `vein redis_conectar(host: obsidian, port: stone, lim: RedisLimites) -> RedisConn` | Validada na forma | `host: obsidian, port: stone` é a assinatura de `net.tcp_connect_host` (`net.ofs:141`). Retorno `monolith`: mesmo padrão acima. `status` = -1 em falha. |
| `vein redis_fechar(c: RedisConn) -> void` | Validada na forma | Mesmo padrão de `tcp_close` (`ofsweb_sock.ofs:110`). Mutação do `monolith` passado como argumento é visível fora (`LANGUAGE_REFERENCE.md:504`). |
| `vein redis_comando(c: RedisConn, args: Array<RedisArg>) -> RedisReply` | Validada (T03, `ofs run`) | Implementada; `Array<monolith>` como parâmetro funciona nos testes. Também `redis_comando_ate(c, args, prazo)`. |
| `vein redis_auth(c: RedisConn, senha: obsidian) -> RedisReply` | Validada (T03, `ofs run`) | Wrapper sobre `redis_comando`. |
| `vein redis_select(c: RedisConn, db: stone) -> RedisReply` | Validada (T03, `ofs run`) | Wrapper sobre `redis_comando`; `db < 0` devolve -1 sem I/O. |
| `vein redis_arg_texto(s: obsidian) -> RedisArg` | Validada (T03, `ofs run`) | Copia `s` com `ofs_str_len` para um bloco `ofs_alloc`, como `ws_send_texto`. Falha de alocação: `len = -1`. |
| `vein redis_liberar(r: RedisReply) -> void` | Validada (T03, `ofs run`) | Libera `bytes` e percorre `itens` recursivamente. Idempotente: zera `tipo`, ponteiros e `itens` ao final. |
| `vein redis_limites_validos(lim: RedisLimites) -> stone` (nova) | Validada (T03, `ofs run`) | Tetos do ADR e negativos. Chamada por `redis_conectar`. |

### 6.3 Constantes e recursão

| Item | Estado | Observação |
|---|---|---|
| `const REDIS_T_*: stone = n` (e os demais tipos) | Validada (T03, `ofs run`) | Constantes de módulo em `redis_resp.ofs`. |
| Campo `itens: Array<RedisReply>` dentro de `RedisReply` | Validada (T03, `ofs run`) | Recursão validada na seção 10. |

## 7. Plano de testes com servidor falso

Servidor falso escrito em OFS, na linha de `websocket/tests/servidor_eco.ofs`. Cada teste sobe o
servidor numa porta da faixa 19601-19699, envia uma sequência roteirizada de bytes e verifica a
`RedisReply` devolvida. Script de execução em `redis/tests/run.sh`, espelhando `websocket/tests/run.sh`.

| # | Roteiro do servidor falso | Resultado esperado |
|---|---|---|
| T1 | `+OK\r\n` | `tipo` = simples, `texto` = `OK`, `status` = 0 |
| T2 | `-ERR unknown\r\n` | `tipo` = erro, `texto` = `ERR unknown`, `status` = 0 (erro do servidor, conexão continua usável) |
| T3 | `:123\r\n` | `tipo` = inteiro, valor 123, `status` = 0 |
| T4 | `$-1\r\n` | `tipo` = nulo, `status` = 0 |
| T5 | `$5\r\nhello\r\n` | `tipo` = bulk, `len` = 5, bytes = `hello` |
| T6 | `$5\r\nhe\x00lo\r\n` | `tipo` = bulk, `len` = 5, bytes preservam o NUL (sem truncar) |
| T7 | `*2\r\n$3\r\nabc\r\n*1\r\n:7\r\n` | `tipo` = array, `itens` com 2 elementos; o segundo é array com 1 inteiro (aninhado) |
| T8 | `$10\r\nabc` e o servidor fecha | `status` = -1 pelo prazo ou fim de conexão; conexão marcada como quebrada; nada vaza |
| T9 | `$10\r\nabc` (bulk truncado) com prazo de 300 ms e o servidor para de enviar | `status` = -1 em até o prazo mais 1 s (granularidade); o teste exige < 3 s; conexão quebrada |
| T10 | Corpo completo `$9\r\n123456789\r\n` com `max_bulk` = 8 (o servidor envia o corpo inteiro) | `status` = -1 em menos de 1 s. A ausência de `ofs_alloc` não é medida por contador (ver README) |
| T11 | `$-5\r\n` | `status` = -1 (negativo inválido, não é nulo) |
| T12 | `$9999999999999\r\n` (overflow de N+2) | `status` = -1 pela regra de 10 dígitos, sem overflow |
| T13 | `*-1\r\n` | `tipo` = nulo (array nulo), `status` = 0 |
| T14 | Array com profundidade acima de `max_depth` (por exemplo 9 níveis) | `status` = -1, sem recursão além do limite |
| T15 | Array completo de 3 itens (`*3`) com `max_items` = 2 e contagem 70000 com o padrão | `status` = -1 em menos de 1 s; a alocação de `itens` não é medida por contador |
| T16 | Linha sem `\r\n` acima de 64 KiB | `status` = -1 (linha de protocolo muito longa) |
| T17 | Servidor que lê o comando e responde em dois pedaços (fragmentação) | `RedisReply` correta; prova que o buffer interno junta os pedaços |
| T18 | Duas respostas em um só envio (`+A\r\n+B\r\n`) | Primeiro comando lê `A`, segundo lê `B` do buffer sem novo `recv` |
| T19 | Envio para servidor que fechou (`EPIPE`) | `status` = -1 e um comando seguinte responde. O caminho de EPIPE é probabilístico (depende do fechamento do servidor); não há verificação direta de SIGPIPE |
| T20 | `redis_liberar` em árvore aninhada | Liberação sem falha. Vazamento não é medido por contador |
| T21 | Array com filho inválido (`*2`, `$3 abc`, `$-5`) | `status` = -1; `tipo` 0 e `itens` vazio; `redis_liberar` duas vezes não quebra (idempotente) |
| T22 | CR e LF em envios separados (`+OK\r`, pausa, `\n`) | `status` = 0 e `+OK`: o parser junta as leituras |
| T23 | `max_total` (bulks de 100 bytes, total 250 e 400) | Com 250: `status` = -1; com 400: a mesma resposta é aceita |
| Config | `redis_limites_validos` e `redis_conectar` | Tetos (512 MiB, 1048576, 32), negativos, `prazo_ms <= 0`, `max_total <= 0`: rejeitados com -1 sem conectar |

Testes de comando e wrapper (`redis_auth`, `redis_select`) ficam depois de T20, com o mesmo servidor
falso, verificando os bytes enviados (`*2\r\n$4\r\nAUTH\r\n...`).

## 8. Próximos passos

1. Validar com o compilador OFS as formas marcadas como não validadas (seção 6), começando por
   recursão de `monolith` e `const`. Se a recursão falhar, aplicar o plano B de D2.
2. Confirmar com o time de `ofsweb` a necessidade de `set_send_timeout` (R5).
3. Escrever a T03 (implementação do parser e do envio) a partir deste ADR.

## 9. Referências

- `websocket/lib/ws_frame.ofs` (prazo absoluto, `ws_send_raw_bytes`, `WsFrame`)
- `websocket/tests/servidor_eco.ofs`, `websocket/tests/run.sh`
- `Obsidian-Fault-Script/ofs/stdlib/net.ofs` (`tcp_connect_host`, `set_timeout`)
- `ofsweb/lib/ofsweb_sock.ofs` (`set_recv_timeout`, `mono_ms`, `recv_into`)
- `Obsidian-Fault-Script/ofs/stdlib/strbuf.ofs` (`append` trunca no NUL)
- `Obsidian-Fault-Script/docs/LANGUAGE_REFERENCE.md` (`monolith`, `Array<T>`, `tremor`/`catch`)

## 10. Registro da validacao (T03)

- Recursao de `monolith` (`itens: Array<RedisReply>`): validada. Compila (`ofs check`) e roda
  (`ofs run`) com tres niveis aninhados e soma correta. Plano B nao usado.
- Constantes de tipo: `const REDIS_T_*: stone = n;` no topo de modulo, validada em `ofs run`.
- Correcoes ao desenho: o `ofsweb_sock.ofs` em uso fica em `Projetos/ofsweb/lib/` (attach
  `../../../../ofsweb/lib/ofsweb_sock.ofs`). `sock.set_recv_timeout` ajusta `SO_RCVTIMEO` e
  `SO_SNDTIMEO`, entao o envio tem prazo (R5 mitigado). `texto` aponta para o mesmo bloco de `bytes`
  (dono), e `redis_liberar` libera esse bloco. Os `Array` ficam com o runtime da linguagem.

### 10.1 Segunda tentativa (correções do revisor)

- `redis_liberar` idempotente: ao final zera `tipo`, `bytes`, `texto`, `len` e `itens`. Falha de
  array (filho inválido) libera os filhos já lidos e devolve `tipo` 0, `status` -1. Causa corrigida:
  antes, o chamador recebia `tipo` ARRAY com itens liberados e um segundo `redis_liberar` fazia
  double free.
- Alocações: `ofs_alloc` nulo vira status -1 em todo ponto (`redis_ler_resposta`, `redis_conectar`,
  `redis_arg_texto`, `redis_arg_bytes`, `redis_comando_ate`, `redis_select`). A documentação da
  linguagem não diz o retorno de `ofs_alloc` em falha; o cliente trata nulo como falha por segurança.
- `max_total` (novo campo de `RedisLimites`, padrão 64 MiB) e `usado` em `RedisConn` (zerado por
  comando). Teto de bytes por resposta, aplicado por `redis_reserva` antes de cada alocação.
- Validação de configuração (`redis_limites_validos`) com os tetos do ADR, negativos e
  `prazo_ms`/`max_total` > 0. Aplicada antes de conectar.
- `redis_conectar` inicializa todos os campos (`fd` -1, ponteiros nulos) antes do uso.
- Testes novos: T10 e T15 com corpo completo e limite baixo (provam o check, ver mutação abaixo),
  T21 (filho inválido e liberação dupla), T22 (CR e LF partidos), T23 (`max_total`), validação de
  configuração, `redis_select(-1)` seguido de comando que responde.
- Mutação: sem o check de `max_bulk`, `max_items` ou `max_total`, o teste correspondente falha.
- Achado aberto (runtime, não do cliente): `ofs run` encerra com falha de segmentação (rc 139) em
  uma sequência de respostas com bulks de ~1 KB: uma resposta com falha de array seguida de outra
  com bulks do mesmo tamanho na mesma execução. Reproduzido também com o código anterior sem liberação
  dupla. O binário nativo (`ofs build`) não falha. Os testes de `max_total` usam bulks de 100 bytes
  para não disparar o caso; o padrão fica documentado no README.
- Limitação mantida: alocação antes do limite não é medida por contador (README, seção Alocação).
