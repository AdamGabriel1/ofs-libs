# codificacao

Base64 (RFC 4648) e SHA-1 (FIPS 180-4) sobre bytes.

- Código: `lib/`. Entrada: `lib/codificacao.ofs` (anexa bytes, Base64 e SHA-1).
- Testes: `bash pacotes/codificacao/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta 0.1.0).

## Uso

`cod_b64_encode`, `cod_b64_decode`, `cod_sha1` (digest de 20 bytes em `out`) e `cod_sha1_hex` (hex, para testes). Extraído do websocket (que ainda mantém sua cópia).

## Limites

Entrada em bytes com comprimento explícito. `cod_bytes.ofs` lê e grava bytes (`cod_get8`, `cod_put8`); a alocação é `ofs_alloc`/`ofs_free`, que o chamador usa. `cod_sha1` e `cod_sha1_hex` não checam falta de memória.

Licença: Apache 2.0 (`LICENSE`).
