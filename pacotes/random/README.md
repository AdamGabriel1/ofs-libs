# random

Bytes aleatórios seguros e tokens (hex e urlsafe) para JWT, sessão e similares.

- Código: `lib/random.ofs`. Uso: `attach {F:pacotes/random/lib/random.ofs}`.
- Funções: `secure_bytes(n)` (hex, 2n caracteres), `token_hex(n)` (hex, 2n caracteres), `token_urlsafe(n)` (n caracteres de `A-Za-z0-9-_`). `n` aceita 1..1024; fora disso o programa lança erro (`quake`).
- Fonte de entropia: `random.secure_bytes` da stdlib do OFS, que usa `getrandom(2)` e cai para `/dev/urandom`. Sem entropia, o programa para com código 1. Não há gerador próprio nem fallback para `random.int`. Ver `docs/adr/0001-fonte-de-entropia.md`.
- `token_urlsafe` usa 6 bits por caractere (byte & 63), sem viés; cada caractere consome um byte.
- Testes: `bash pacotes/random/tests/run.sh`.
- Licença: Apache 2.0 (`LICENSE`).
