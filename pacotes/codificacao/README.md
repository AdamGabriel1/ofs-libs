# codificacao

Base64 (RFC 4648) e SHA-1 (FIPS 180-4) sobre bytes.

- Código: `lib/`. Entrada: `lib/codificacao.ofs` (anexa bytes, Base64 e SHA-1).
- Testes: `bash pacotes/codificacao/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta 0.1.0).

## Uso

- `cod_b64_encode(data, len)` devolve o texto Base64.
- `cod_b64_decode(s, out, cap)` devolve o número de bytes decodificados, ou -1. `cap` é o tamanho de `out`; se `cap` for menor que `3 * len(s) / 4`, devolve -1 antes de escrever.
- `cod_sha1(data, len, out)` grava o digest de 20 bytes em `out` e devolve 0, ou -1 se faltar memória.
- `cod_sha1_hex(s)` devolve o digest em hex (para testes) ou "" se faltar memória.

Extraído do websocket (que ainda mantém sua cópia).

## Limites

Entrada em bytes com comprimento explícito. `cod_bytes.ofs` lê e grava bytes (`cod_get8`, `cod_put8`); a alocação é `ofs_alloc`/`ofs_free`, que o chamador usa. Falta de memória em `ofs_alloc` é checada em `cod_sha1` e `cod_sha1_hex`; o chamador de `cod_sha1` deve testar o retorno.

Política de Base64: o decodificador aceita padding com bits de sobra (ex.: `Zm9=` decodifica `fo`). É uma escolha deliberada, mantida por compatibilidade; não é validado se os bits de sobra são zero.

Licença: Apache 2.0 (`LICENSE`).
