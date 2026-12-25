# hmac

HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib.

- Código: `lib/`. Entrada: `lib/hmac.ofs`. Depende de `codificacao`.
- Testes: `bash pacotes/hmac/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-hmac-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Uso

- `hmac_sha256(chave, msg)`: HMAC-SHA256 em hex minúsculo (64 caracteres). Chave longa (mais de 64 bytes) é reduzida com sha256 antes.
- `hmac_igual_ct(a, b)`: compara dois textos em tempo constante no conteúdo (o tamanho pode vazar).

- `hmac_sha256_bytes(chave, nchave, msg, nmsg)`: mesma saída, mas chave e mensagem são bytes (ponteiro `*stone` + tamanho) e podem conter byte `0`.

`hmac_sha256` e `hmac_igual_ct` recebem texto (`obsidian`) e não podem conter byte `0`.

## Chave e mensagem com byte 0

`obsidian` termina no primeiro byte 0: para chave ou mensagem binária use `hmac_sha256_raw`, que recebe ponteiro e tamanho.
