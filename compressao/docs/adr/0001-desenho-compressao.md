# ADR 0001: Desenho da biblioteca de compressão (zlib, gzip, raw, Adler-32, CRC-32) em OFS

- Status: proposta (T02-design). Nenhum código implementado nesta etapa.
- Data: 2026-12-04
- Escopo: pasta `ofs-fase4/compressao/`
- Padrão seguido: `ofs-fase4/regex/` (monolith de resultado com `ok`/`erro`, `tests/run.sh`) e `ofs-fase4/redis/` (ADR com seção de verificação de fatos da T01).

## 1. Contexto

A fase 4 precisa de compressão DEFLATE com os envelopes do RFC 1950 (zlib), RFC 1952 (gzip) e o
deflate cru (RFC 1951), além de Adler-32 e CRC-32. A stdlib do OFS já tem partes disso, mas
espalhadas e acopladas:

| Peça | Onde está | Situação |
|---|---|---|
| Inflate estilo puff (fixo, dinâmico, stored), em passos | `Obsidian-Fault-Script/ofs/stdlib/png.ofs`, seção `inflate` (estado global de módulo, de `:77` a cerca de `:575`) | Decodifica os três tipos de bloco. Atrelado a `png`. |
| `inflate_zlib` e `inflate_raw` | `png.ofs:549` e `png.ofs:571` | Pulam 2 bytes de cabeçalho **sem validá-los**; não conferem Adler-32; retornam `bool`, sem código de erro. |
| Deflate LZ77 + Huffman fixo | `Obsidian-Fault-Script/ofs/stdlib/zip.ofs` (portado do Moon `core/image.ofs`) | Só bloco fixo. Mistura com I/O de arquivo, leitura de diretório e formato ZIP. |
| CRC-32 (`0xEDB88320`) | `Obsidian-Fault-Script/ofs/stdlib/sha256.ofs:238` (`crc32_update`) | Utilizável. Depende de `_crc_init` e da tabela no mesmo módulo. |
| Adler-32 | não existe | A implementar. |
| Wrapper gzip | não existe | A implementar. |

### 1.1 Verificação dos fatos da T01

| Fato | Situação | Evidência |
|---|---|---|
| `png.ofs` depende de `canvas` | Confirmado | `png.ofs:14` `attach {canvas}`. O uso de canvas está em `png.draw`, `:781` em diante. Importar `png.ofs` carrega `canvas` mesmo para decodificar. |
| `zip.ofs` depende de `png.ofs` | Confirmado | `zip.ofs:35` `attach {F:png.ofs}`, e `zip.ofs:36` `attach {F:sha256.ofs}`. |
| Inflate com passos (`inflate_begin`/`inflate_step`/`inflate_take`) | Confirmado | `png.ofs:425`, `:484`, `:533`, `:539`. |
| Inflate com estado global de módulo | Confirmado | `png.ofs:78-91` (`_in`, `_pos`, `_bitbuf`, `_out`, `_lcount`...). Duas chamadas em sequência compartilham estado. |
| Blocos dinâmicos e fixos decodificados | Confirmado | `png.ofs:239` (`_fixed`), `:263` (`_dynamic`), `:382-385` (tipos 1 e 2). |
| Deflate do zip só com Huffman fixo | Confirmado | `zip.ofs:101` ("LZ77 + Huffman fixo"). Não há bloco dinâmico no encoder. |
| CRC-32 pode ser extraído de `sha256.ofs` | Confirmado | `sha256.ofs:219-247`. Sem dependências fora do módulo. |
| Checagem de código de Huffman incompleto ou sobrescrito no inflate | Não encontrada | Busca por `incomplet`, `oversub`, `ENOUGH` em `png.ofs` não retornou nada. Deve ser confirmada na leitura linha a linha durante a extração (seção 6, risco R2). |
| Strings `obsidian` terminam em NUL | Confirmado | `LANGUAGE_REFERENCE.md` (escapes, `\x00` é erro de compilação). Por isso a entrada binária vai por endereço (`stone`), nunca por `obsidian`. |
| Acesso a memória crua exige `fracture` | Confirmado | `LANGUAGE_REFERENCE.md:300` e `:322`. `png.ofs` usa `fracture` nos helpers `_gb`, `_pb`, `_rw`, `_ww`. |
| `python3` com zlib disponível | Confirmado | `/home/adam/.venvs/team/bin/python3`, zlib 1.3.1 (zlib-ng). |
| Binário `ofs` no PATH | Confirmado | `/home/adam/.local/bin/ofs`. Os `run.sh` de regex e redis carregam `~/.local/bin/ofs.env`. |

### 1.2 Restrições da linguagem que afetam o desenho

- Não há genéricos. Cada função tem assinatura fixa. Os tipos de byte e comprimento são `stone` (inteiro de 64 bits).
- Endereços de bytes são `stone`. Ponteiros tipados (`*u8`) só aparecem dentro de `fracture`, para evitar avisos de ponteiro (`LANGUAGE_REFERENCE.md:297-322`).
- Memória de saída vem de `ofs_alloc` e é liberada com `ofs_free`. Nunca com `free` do C.
- Não há exceção para uso comum. Os erros são códigos, como em `regex` (`Re.erro`) e `redis` (`RedisReply.status`).
- `strata` com payload aceita só `stone`, `crystal`, `bool` e `obsidian`. Não cabe buffer, então não serve como resultado com bytes.

## 2. Decisões

### D1. Extrair o núcleo para a pasta nova. Não importar `png.ofs` nem `zip.ofs`

**Decisão.** A biblioteca copia (com origem registrada em comentário) o algoritmo de inflate, o de deflate fixo e o CRC-32. Ela não faz `attach` de nenhum arquivo de `Obsidian-Fault-Script/`.

**Justificativa.**
- Importar `png.ofs` puxa `canvas` (`png.ofs:14`). Uma biblioteca de compressão não deve depender de janela, pixels ou desenho.
- Importar `zip.ofs` puxa `png.ofs`, que puxa `canvas`, e ainda carrega I/O de arquivo e formato ZIP. O acoplamento é transitivo.
- O inflate atual não serve como base de API. Ele pula o cabeçalho zlib sem validar, não confere Adler-32, retorna `bool` e guarda estado em globais de módulo. Mesmo sem o canvas, seria preciso alterá-lo. Alterar código compartilhado com `png` e `zip` afeta esses dois módulos.
- Copiar isola a mudança. A cópia pode evoluir sem risco de regressão no PNG e no ZIP.

**Custo aceito.** Duplicação de código entre `Obsidian-Fault-Script/ofs/stdlib/` e `ofs-fase4/compressao/`. Cada trecho copiado leva comentário com a origem (arquivo e linha de `Obsidian-Fault-Script` no momento da cópia). Se a stdlib corrigir um bug, a correção precisa ser portada à mão. Registrado como risco R1.

**Alternativa descartada.** Extrair `png.ofs` para um módulo `inflate.ofs` compartilhado e fazer `png` e `zip` importarem dele. Isso mudaria arquivos fora de `ofs-fase4/`, fora do escopo desta tarefa, e exige coordenar com a stdlib.

### D2. Estado por instância (monolith), não por globais

**Decisão.** O inflate guarda entrada, posição, buffer de bits e saída em um `monolith Inflador`, passado por referência (`LANGUAGE_REFERENCE.md`, seção 5: monolith passado como argumento vai por referência). Não há globais de módulo para estado de decodificação.

**Justificativa.** Permite duas decodificações independentes no mesmo programa, sem ordem de chamada oculta. Também elimina o `_tables_alloc` preguiçoso que depende de `_lcount == 0`.

**Consequência.** As tabelas de Huffman (contagem e símbolos) ficam no monolith. Os tamanhos são fixos por tipo de bloco (288, 30 e 19 símbolos), então são alocadas uma vez por instância.

### D3. Módulos e responsabilidades

Pasta `ofs-fase4/compressao/lib/`:

| Arquivo | Namespace | Conteúdo | Origem |
|---|---|---|---|
| `lib/compressao.ofs` | (nenhum) | Ponto de entrada. Faz `attach` dos outros módulos. Quem usa a biblioteca faz só `attach {F:../lib/compressao.ofs}`. | novo |
| `lib/saida.ofs` | `saida` (monolith `Saida`) | Tipo de resultado e liberação. | novo |
| `lib/somas.ofs` | `somas` | `adler32`, `crc32`. | `crc32` de `sha256.ofs:219-247`; `adler32` novo |
| `lib/inflate.ofs` | `inflate` | Descompressão DEFLATE cru (stored, fixo, dinâmico), sem envelope. | `png.ofs:77-332` e `:425-547`, adaptado (D2, D4) |
| `lib/deflate.ofs` | `deflate` | Compressão DEFLATE cru, LZ77 com Huffman fixo, bloco final único. | `zip.ofs` (seção deflate, `:101` em diante), separada de I/O de ZIP |
| `lib/zlib.ofs` | `zlib` | Envelope RFC 1950: cabeçalho de 2 bytes e trailer Adler-32 big-endian. | novo, usa `inflate`, `deflate`, `somas` |
| `lib/gzip.ofs` | `gzip` | Envelope RFC 1952: cabeçalho `1f 8b`, trailer CRC-32 e ISIZE, little-endian. | novo, usa `inflate`, `deflate`, `somas` |

**Nota sobre nomes.** Os namespaces são curtos e não colidem com os de `png`, `zip`, `sha256` e `canvas` (módulos de `Obsidian-Fault-Script`). Antes de codificar, confirmar que nenhum desses nomes é palavra reservada, usando o `ofs` real.

### D4. Contratos de função

Tipos: entrada binária é `(ptr: stone, n: stone)`, com `ptr` um endereço de `n` bytes. Saída é `Saida`. Todos os comprimentos são `stone`. Nenhuma função recebe `obsidian` para dados binários.

**Resultado** (`lib/saida.ofs`):

```
monolith Saida {
    ok: bool        // true quando erro == 0
    erro: stone     // código (tabela da seção 3); 0 = sem erro
    ptr: stone      // endereço do buffer de ofs_alloc; 0 quando não há saída
    len: stone      // bytes válidos em ptr
}
vein saida_liberar(s: Saida) -> void    // ofs_free(s.ptr) quando ptr != 0; zera ptr e len
```

**Envelopes e raw:**

```
namespace zlib {
    vein comprimir(ptr: stone, n: stone) -> Saida     // RFC 1950: 78 9c, deflate fixo, Adler-32
    vein descomprimir(ptr: stone, n: stone) -> Saida  // exige cabeçalho válido, FDICT = 0, Adler-32 conferido
}
namespace gzip {
    vein comprimir(ptr: stone, n: stone) -> Saida     // 1f 8b 08 00 00000000 00 ff (MTIME 0, XFL 0, OS 255)
    vein descomprimir(ptr: stone, n: stone) -> Saida  // um membro; FEXTRA/FNAME/FCOMMENT/FHCRC aceitos e pulados; CRC-32 e ISIZE conferidos
}
namespace deflate {
    vein comprimir_cru(ptr: stone, n: stone) -> Saida // RFC 1951, sem envelope
}
namespace inflate {
    vein descomprimir_cru(ptr: stone, n: stone) -> Saida
}
namespace somas {
    vein adler32(ptr: stone, n: stone, anterior: stone) -> stone   // inicial 1; encadeável
    vein crc32(ptr: stone, n: stone, anterior: stone) -> stone     // inicial 0; encadeável; mesma convenção de sha256.crc32_update
}
```

**Regras dos contratos:**
- `n == 0` é entrada válida. `comprimir` de vazio gera o stream mínimo (`zlib`: `78 9c 03 00 00 00 00 01`). `ptr == 0` com `n > 0` é erro 14.
- Quando `ok` é falso, `ptr` é 0 e nenhum buffer fica alocado. Não há saída parcial.
- Sem exceção. Nenhuma função usa `throw`, `tremor` ou `catch`.
- `somas.crc32` mantém a convenção de `sha256.crc32_update`: passa o valor anterior, e a função faz a inversão inicial e final. Assim um CRC calculado por partes bate com o de `zlib`.

### D5. Tratamento de erro por código

Códigos (campo `erro`, valor `stone`):

| Código | Significado | Onde ocorre |
|---|---|---|
| 0 | sem erro | todos |
| 1 | cabeçalho zlib inválido (`(CMF*256+FLG) % 31 != 0`, ou `CMF & 15 != 8`) | `zlib.descomprimir` |
| 2 | FDICT ativo (dicionário preset não suportado) | `zlib.descomprimir` |
| 3 | método ou janela não suportados (`CINFO > 7`) | `zlib.descomprimir` |
| 4 | cabeçalho gzip inválido (`ID1/ID2`, `CM != 8`, bits reservados em `FLG`) | `gzip.descomprimir` |
| 5 | stream truncado (entrada acabou antes do último bloco ou do trailer) | todos os `descomprimir` |
| 6 | Huffman inválido (código sobrescrito ou incompleto fora do caso permitido, símbolo ou distância fora da tabela) | `inflate`, via `descomprimir` |
| 7 | distância maior que a saída já produzida | `inflate`, via `descomprimir` |
| 8 | Adler-32 do trailer não confere | `zlib.descomprimir` |
| 9 | CRC-32 do trailer não confere | `gzip.descomprimir` |
| 10 | ISIZE (tamanho mod 2^32) não confere | `gzip.descomprimir` |
| 11 | bytes sobrando depois do fim do stream | `zlib.descomprimir`, `gzip.descomprimir` |
| 12 | saída passou do limite `LIMITE_SAIDA` (64 MiB) | `inflate` (proteção contra bomba de descompressão) |
| 13 | memória insuficiente (`ofs_alloc` devolveu 0) | todos |
| 14 | argumento inválido (`ptr == 0` com `n > 0`, ou `n < 0`) | todos |

A tabela é a fonte única. Os testes conferem o código exato, não só `ok == false`.

**Ordem de checagem no `descomprimir` de zlib.** Cabeçalho (1, 2, 3) antes de decodificar. Adler-32 (8) e sobra (11) depois. Isso permite que um teste de corrupção do trailer retorne 8 e não 5.

### D6. Escopo da v1

**Incluído:**
- Inflate com blocos stored, fixo e dinâmico (decodificação completa do RFC 1951).
- Deflate com LZ77 e bloco fixo. Bloco final único, com `BFINAL = 1`.
- Envelopes zlib e gzip, cada um com comprimir e descomprimir.
- Raw comprimir e descomprimir.
- Adler-32 e CRC-32, encadeáveis.
- Limite de saída de 64 MiB na descompressão.

**Não é mudança de escopo, é correção de premissa:** o pedido diz "Huffman dinâmico fora". Isso vale para o **encoder**. O **decoder** de dinâmico entra na v1, por três motivos. Primeiro, o RFC exige. Segundo, `zlib` e `gzip` do Python e dos sistemas reais geram blocos dinâmicos para entradas maiores, e a interoperabilidade (seção 5) depende disso. Terceiro, o `png.ofs` já tem o código (`:263`), então o custo é a extração.

### D7. Fora da v1, e por quê

| Item | Decisão | Motivo |
|---|---|---|
| Huffman dinâmico no **encoder** | Fora | Exige construir árvores por frequência e serializar tabelas. O bloco fixo já é válido, e a compressão é menor mas correta. Pode vir depois sem mudar a API. |
| Streaming (`begin`/`step`/`take`) | Fora | Nenhum requisito da fase 4 pede entrada em pedaços. A API de uma chamada limita a memória pelo `LIMITE_SAIDA`. O modo em passos do `png.ofs` existe por causa do pacing de imagem, que não se aplica aqui. |
| Nível de compressão configurável | Fora | Sem nível, a API fica estável. Um parâmetro `nivel` sem efeito seria enganoso. |
| Dicionário preset (FDICT) | Fora (código 2) | Raro, e o RFC exige um identificador de dicionário que a biblioteca não tem. |
| Multi-membro gzip | Fora (código 11) | O RFC permite, mas o caso comum é um membro. Pode ser somado depois, repetindo `descomprimir` sobre o restante. |
| gzip com `FHCRC` conferido | Fora (pulado) | O campo é aceito e pulado. A validação do CRC do cabeçalho não é exigida pelo RFC 1952. |
| Arquivo (`fopen`) como entrada | Fora | A biblioteca recebe endereço e tamanho. Quem lê o arquivo é o chamador. Mantém a biblioteca livre de I/O, como `regex`. |
| Verificação de Huffman incompleto | Dentro, se a leitura confirmar a falta | Ver risco R2. Sem ela, um stream corrompido pode decodificar silenciosamente. |

## 3. Consequências

**Positivas.**
- A biblioteca não tem dependência de `canvas`, `png` ou `zip`. Pode ser usada sozinha.
- Erro por código deixa o chamador decidir. Nenhum caminho esconde falha.
- A extração corrige o que o inflate atual deixa passar: cabeçalho, Adler-32 e sobras.
- A API é uniforme (`Saida` em todo lugar), como `Re` e `ReMatch` em `regex`.

**Negativas.**
- Duplicação de código com `Obsidian-Fault-Script` (R1).
- O deflate fixo gera saída maior que a do `zlib` em entradas grandes. Os testes de interoperabilidade comparam o **conteúdo** descomprimido, nunca os bytes comprimidos.
- O interpretador `ofs run` é mais lento que o nativo. Testes de tamanho grande podem demorar. Os testes usam entradas até 64 KiB, e um teste de 1 MiB fica como bench separado.

## 4. Lista de arquivos a criar

Só o ADR foi criado nesta etapa. Os demais serão criados na implementação:

- `ofs-fase4/compressao/docs/adr/0001-desenho-compressao.md` (este arquivo, criado)
- `ofs-fase4/compressao/lib/compressao.ofs`
- `ofs-fase4/compressao/lib/saida.ofs`
- `ofs-fase4/compressao/lib/somas.ofs`
- `ofs-fase4/compressao/lib/inflate.ofs`
- `ofs-fase4/compressao/lib/deflate.ofs`
- `ofs-fase4/compressao/lib/zlib.ofs`
- `ofs-fase4/compressao/lib/gzip.ofs`
- `ofs-fase4/compressao/tests/run.sh`
- `ofs-fase4/compressao/tests/test_somas.ofs`
- `ofs-fase4/compressao/tests/test_inflate.ofs`
- `ofs-fase4/compressao/tests/test_deflate.ofs`
- `ofs-fase4/compressao/tests/test_zlib.ofs`
- `ofs-fase4/compressao/tests/test_gzip.ofs`
- `ofs-fase4/compressao/tests/test_roundtrip.ofs`
- `ofs-fase4/compressao/tests/test_interop.ofs` (usa fixtures gerados por `python3 -I`)
- `ofs-fase4/compressao/README.md`

## 5. Testes

**Vetores conhecidos** (gerados com o zlib 1.3.1 deste ambiente e conferidos):

| Caso | Entrada | Saída esperada | Arquivo |
|---|---|---|---|
| Adler-32 de vazio | `""` | `0x00000001` | `test_somas.ofs` |
| Adler-32 (RFC 1950 / Wikipedia) | `"Wikipedia"` | `0x11E60398` | `test_somas.ofs` |
| CRC-32 (check value) | `"123456789"` | `0xCBF43926` | `test_somas.ofs` |
| CRC-32 encadeado | `"1234"` + `"56789"` | igual ao de `"123456789"` | `test_somas.ofs` |
| zlib de vazio | `""` | `78 9c 03 00 00 00 00 01` | `test_zlib.ofs` |
| zlib de `"abc"` (descomprimir) | `78 da 4b 4c 4a 06 00 02 4d 01 27` | `"abc"` | `test_zlib.ofs` |
| zlib de `"a"` (descomprimir) | `78 da 4b 04 00 00 62 00 62` | `"a"` | `test_zlib.ofs` |
| zlib stored (descomprimir) | `78 01 01 03 00 fc ff 61 62 63 02 4d 01 27` | `"abc"` | `test_zlib.ofs` |
| gzip de vazio | `""` | `1f 8b 08 00 00 00 00 00 00 ff 03 00 00 00 00 00 00 00 00 00` | `test_gzip.ofs` |
| gzip de `"abc"` (descomprimir) | `1f 8b 08 00 00 00 00 00 02 ff 4b 4c 4a 06 00 c2 41 24 35 03 00 00 00` | `"abc"` | `test_gzip.ofs` |
| Raw de `"abc"` | `4b 4c 4a 06 00` | `"abc"` | `test_inflate.ofs` |
| Raw stored | `01 03 00 fc ff 61 62 63` | `"abc"` | `test_inflate.ofs` |

Observação sobre o gzip de vazio: o trailer é `00000000` (CRC-32 de vazio) e `00000000` (ISIZE). O vetor acima é o esperado pelo RFC. A implementação deve gerar exatamente esses bytes. A conferência final é feita pelo `gzip` do sistema, nos testes de interoperabilidade.

**Roundtrip** (`test_roundtrip.ofs`): para cada entrada, `descomprimir(comprimir(x)) == x`, nos três envelopes. Entradas: vazio, 1 byte, 258 bytes de `a` (distância 1 com comprimento máximo), 4096 bytes com padrão repetido, 65536 bytes pseudoaleatórios gerados por LCG com semente fixa, e um texto com NUL no meio (para provar que a entrada binária não é truncada).

**Erros** (em `test_zlib.ofs` e `test_gzip.ofs`): cada código da tabela D5 tem pelo menos um caso. O teste compara o código exato. Exemplos: CMF com `CM != 8` (3), FCHECK errado (1), Adler-32 com um bit trocado (8), CRC-32 trocado (9), ISIZE trocado (10), byte extra no fim (11), entrada cortada no meio (5), distância 1 com saída vazia (7).

**Comparação com zlib externo** (`test_interop.ofs`, chamado por `run.sh`):
- `run.sh` roda `python3 -I -c` para gerar, em diretório temporário criado com `mktemp -d`, os arquivos de entrada e as versões comprimidas por `zlib.compress`, `gzip.compress` e `zlib.compressobj(wbits=-15)`. Entradas: as mesmas do roundtrip, mais um texto de 200 KiB com blocos dinâmicos.
- `test_interop.ofs` descomprime esses arquivos com a biblioteca e compara com a entrada original (cobre o decoder dinâmico, que é o que mais precisa de teste).
- Em sentido inverso, `test_interop.ofs` escreve o resultado de `comprimir` em arquivo, e `run.sh` confere com `zlib.decompress`, `gzip.decompress` e `zlib.decompressobj(wbits=-15)`. Compara bytes do conteúdo, nunca bytes comprimidos.
- Se `python3` não existir, `run.sh` imprime `SKIP interop (sem python3)` e não falha. Os demais testes continuam obrigatórios.

**Execução.** Mesmo padrão de `regex/tests/run.sh`: roda cada `test_*.ofs` com `ofs run`, conta `PASS` e falha se houver `FAIL` ou código de saída diferente de zero.

## 6. Riscos

| ID | Risco | Severidade | Mitigação |
|---|---|---|---|
| R1 | Duplicação com `Obsidian-Fault-Script`. Correções na stdlib não chegam aqui. | Média | Comentário de origem em cada trecho copiado, com arquivo e linha. Revisão ao fechar a fase 4. |
| R2 | O inflate de `png.ofs` pode aceitar código de Huffman incompleto ou sobrescrito. | Alta | Na extração, ler `_dynamic` e `_construct` linha a linha e portar a checagem do puff.c (código 6). Teste com tabela sobrescrita escrita à mão. |
| R3 | `inflate_zlib` atual pula o cabeçalho sem validar. Copiar a lógica sem corrigir reproduz o problema. | Alta | D5 exige a validação. Teste de cabeçalho inválido (código 1) é obrigatório. |
| R4 | `ofs run` lento para entradas grandes. | Média | Entradas de teste até 64 KiB. Bench separado. |
| R5 | Nomes de namespace colidirem com palavras reservadas ou com módulos da stdlib. | Baixa | Conferir com `ofs run` antes da codificação. |
| R6 | Trecho de `png.ofs` usa `fracture` e `*u8` com avisos de ponteiro, que viram erro com `OFS_STRICT_FAULT=1`. | Média | Usar a forma `(base + i) as *u8` dentro de `fracture`, como `png.ofs`. Rodar a suíte com `OFS_STRICT_FAULT=1` (modo dos testes do repositório, `LANGUAGE_REFERENCE.md:322`). |
| R7 | `LIMITE_SAIDA` de 64 MiB pode ser pouco para algum uso futuro. | Baixa | Constante única em `inflate.ofs`. Subir é mudança de uma linha. |

## 7. Pendências para a implementação

- Confirmar, na leitura de `png.ofs:263-330`, se o construtor de Huffman checa código incompleto (R2).
- Confirmar o nome de cada namespace com o `ofs` real (R5).
- Confirmar que `saida_liberar` recebe `Saida` por referência (monolith) e zera `ptr`, para evitar liberação dupla.
- Definir a convenção final de `ptr` como `stone` ou `*u8` dentro de `fracture` ao escrever o código (R6).
