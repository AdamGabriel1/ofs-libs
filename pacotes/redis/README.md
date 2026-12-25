# redis (cliente RESP2 em OFS)

Cliente Redis para OFS, protocolo RESP2. Desenho em `docs/adr/0001-desenho-redis.md`.

## Arquivos

- `lib/redis_resp.ofs`: tipos (`RedisLimites`, `RedisConn`, `RedisReply`) e parser RESP2.
- `lib/redis_cliente.ofs`: conexao, comando generico, `redis_auth`, `redis_select` e os comandos de alto nivel `redis_get`, `redis_set`, `redis_del`, `redis_exists`, `redis_incr`, `redis_expire`.
- `tests/servidor_falso.ofs`: servidor falso roteirizado (porta 19601).
- `tests/run.sh`: executa a suite. Rode a partir desta pasta: `bash tests/run.sh`.

## API

```
redis_limites_padrao() -> RedisLimites
redis_limites_validos(lim: RedisLimites) -> stone  // 1 valido, 0 invalido (tetos abaixo)
redis_conectar(host: obsidian, port: stone, lim: RedisLimites) -> RedisConn   // status -1 se a config for invalida ou a conexao falhar
redis_fechar(c: RedisConn)
redis_arg_texto(s: obsidian) -> RedisArg          // copia; texto obsidian termina em NUL (NUL no meio chega truncado)
redis_arg_bytes(p: *stone, n: stone) -> RedisArg  // copia; aceita NUL
redis_arg_liberar(a: RedisArg) / redis_args_liberar(args: Array<RedisArg>)
redis_comando(c, args: Array<RedisArg>) -> RedisReply
redis_comando_ate(c, args, prazo_ms_absoluto) -> RedisReply
redis_auth(c, senha: obsidian) -> RedisReply   // AUTH; ver aviso de senha abaixo
redis_select(c, db: stone) -> RedisReply
redis_get(c, chave: obsidian) -> RedisReply          // GET
redis_set(c, chave: obsidian, valor: obsidian) -> RedisReply   // SET
redis_del(c, chave: obsidian) -> RedisReply          // DEL (um argumento)
redis_exists(c, chave: obsidian) -> RedisReply       // EXISTS (um argumento; inteiro 0 ou 1)
redis_incr(c, chave: obsidian) -> RedisReply         // INCR (inteiro)
redis_expire(c, chave: obsidian, segundos: stone) -> RedisReply   // EXPIRE; segundos < 0 nao envia (status -1)
redis_liberar(r: RedisReply)                      // libera a resposta (quem recebe)
```

`redis_liberar` e idempotente: depois de liberar, `r` fica com `tipo` 0 e sem ponteiros, entao uma
segunda chamada sobre o mesmo valor nao faz nada. Quem recebe a resposta deve liberar uma vez; a
segunda chamada e segura, mas nao e necessaria. Resposta com `status` -1 ja vem zerada (nada a liberar).

`RedisReply.tipo` usa as constantes `REDIS_T_SIMPLES`, `REDIS_T_ERRO`, `REDIS_T_INTEIRO`,
`REDIS_T_BULK`, `REDIS_T_NULO`, `REDIS_T_ARRAY`. Valor de simples, erro e bulk fica em `bytes`/`len`
(`texto` aponta para o mesmo bloco). Inteiro fica em `len`. Arrays em `itens`.

`status`: `0` resposta valida (inclui `-ERR` do servidor, a conexao segue usavel); `-1` erro de
transporte, prazo, protocolo ou limite. Depois de `-1` causado por transporte, prazo, protocolo ou
limite, a conexao fica quebrada e os comandos seguintes devolvem `-1` sem I/O: reconecte.

Dois casos de `-1` nao quebram a conexao, porque nada e enviado: argumento invalido (`redis_select`
com `db < 0`, e comando vazio, `redis_comando` com zero argumentos). Nesses casos o comando seguinte
na mesma conexao funciona (coberto por `tests/test_redis_comandos.ofs`).

## Limites padrao

| Campo | Padrao | Teto aceito |
|---|---|---|
| `max_bulk` | 8 MiB (8388608), verificado antes da alocacao | 512 MiB (536870912) |
| `max_items` | 65536 elementos por array, antes da leitura | 1048576 |
| `max_depth` | 8 niveis de array aninhado | 32 |
| `prazo_ms` | 5000 ms por comando (prazo absoluto, granularidade de 1 s) | deve ser > 0 |
| `max_total` | 64 MiB (67108864) de bytes alocados por resposta, somando bulks, simples e erros; verificado antes de cada alocacao | deve ser > 0 |

`redis_conectar` valida a configuracao antes de abrir o socket: valor acima de um teto, negativo
onde nao cabe, `prazo_ms <= 0` ou `max_total <= 0` devolve status -1 sem conectar.

Linha de protocolo (`+`, `-`, `:`, `$`, `*`) tem no maximo 64 KiB. Comprimento negativo so aceita
`-1` (nulo).

## Senha e transporte

`redis_auth` envia a senha em **texto puro** no socket: o cliente nao tem TLS. Use somente em
loopback (`127.0.0.1`) ou em tunel confiavel (ex.: SSH). Nao conecte a um Redis remoto em claro.
Nao ha mudanca de comportamento: o aviso e so documentacao.

## Prazo

`prazo_ms` vale por operacao de comando: o envio da requisicao e a leitura da resposta compartilham o
mesmo prazo absoluto (`sock.mono_ms`). Ele **nao** cobre a conexao. `redis_conectar` usa
`net.tcp_connect_host`, que tem limite de 15 s por operacao (`SO_RCVTIMEO`/`SO_SNDTIMEO`) e nao tem
limite para `getaddrinfo` com nome de host. Esses 15 s ficam fora do prazo do comando.

`sock.set_recv_timeout(fd, secs)` (pacote `ofsweb`) ajusta **dois** campos de socket:
`SO_RCVTIMEO` e `SO_SNDTIMEO`. O cliente o usa para aplicar o restante do prazo em cada `recv` e
em cada `send`. A granularidade e de 1 s (valor em segundos, arredondado para cima).

## Alocacao

"Sem alocacao antes do limite" **nao e medido por contador**. Os limites (`max_bulk`, `max_items`,
`max_depth`, `max_total`) sao checados antes de cada `ofs_alloc` que depende do tamanho declarado
pelo servidor, e os testes verificam o status -1 e o tempo, nao a ausencia de alocacao. A
documentacao da linguagem (`Obsidian-Fault-Script/docs/LANGUAGE_REFERENCE.md`) nao dita o retorno de
`ofs_alloc` em falha; por isso o cliente trata ponteiro nulo como erro (status -1) em todo ponto de
alocacao.

## Nao suportado

- Pipelining (um comando por vez, ida e volta).
- RESP3 e `HELLO`.
- Pub/Sub.
- Pool de conexoes.
- TLS e ACL alem de `AUTH senha`.

## Testes

Redis e valkey nao estao instalados nesta maquina. Por isso os testes usam o servidor falso
(`tests/servidor_falso.ofs`), que responde conforme o marcador `cen_*` do pedido e devolve o pedido
como bulk quando nao ha marcador (eco). A suite cobre parser, comandos, limites, prazo e loopback.

Limitacoes conhecidas dos testes:

- O caminho de EPIPE/ECONNRESET do loopback e probabilistico: depende de quando o servidor fecha a
  conexao. O teste verifica o `-1` e que um comando seguinte responde, nao o erro de envio em si.
- Os testes de limite provam o status -1 e que a resposta sai antes do prazo, nao que nada foi
  alocado antes do limite.
- `ofs run` (usado por `tests/run.sh`) encerra com falha de segmentacao no cenario de uma resposta
  com bulks de ~1 KB (1000 bytes) seguida de falha de array e, depois, de outra resposta com bulks
  do mesmo tamanho na mesma execucao. O mesmo padrao ocorre no codigo anterior a esta correcao
  (verificado sem liberar a resposta com falha). O binario nativo (`ofs build`) roda sem falha. Por isso o teste de `max_total`
  usa bulks de 100 bytes. Isso e um achado do runtime, nao do cliente, e fica aberto.

Dependencia: pacote `ofsweb` (`[deps]` em `ofs.claim`), carregado com `attach {ofsweb}`. Instale com `ofs quarry install`.

## Erros do servidor

`status 0` diz só que a resposta chegou. Para saber se o comando foi aceito (senha certa em `redis_auth`, banco válido em `redis_select`), use `redis_ok(r)`. Ao reconectar, chame `redis_auth` e `redis_select` de novo.
