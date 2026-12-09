# ADR 0001: fonte de entropia

Status: aceita.

## Contexto

O pacote precisa de bytes criptograficamente seguros para tokens de JWT e sessão. A stdlib do OFS (`ofs/stdlib/random.ofs`) já expõe `secure_bytes(n)` e `secure_fill`, baseados em `getrandom(2)` com reserva em `/dev/urandom`, e para o programa se não houver entropia. Já existe o `random.secure_bytes` usado pelo pacote `uuid`.

## Decisão

Reusar `random.secure_bytes` da stdlib, sem nova fonte nem gerador próprio. `random.int`, `random.float` e `random.seed` são xoshiro256**, não seguros, e não são usados aqui.

## Consequências

- `uuid` e `random` compartilham a mesma fonte.
- Em Windows, a stdlib usa `random_windows.ofs` com a mesma API (`BCryptGenRandom`). Não testado neste pacote.
- Falha de entropia encerra o programa em vez de devolver valor fraco.
