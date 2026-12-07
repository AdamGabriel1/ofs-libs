# codificacao

Base64 (RFC 4648) e SHA-1 (FIPS 180-4) sobre bytes.

- Código: `lib/`. Entrada: `lib/codificacao.ofs` (anexa bytes, Base64 e SHA-1).
- Testes: `bash pacotes/codificacao/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

`cod_b64_encode`, `cod_b64_decode` e `cod_sha1_hex`. Extraído do websocket (que ainda mantém sua cópia).

## Limites

Entrada em bytes com comprimento explícito; use `cod_bytes.ofs` para alocar.

Licença: Apache 2.0 (`LICENSE`).
