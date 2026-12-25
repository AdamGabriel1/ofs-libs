# uuid

UUID v4 e v7 com validacao, sobre random.secure_bytes da stdlib

- Código: `lib/`. Entrada: `lib/uuid.ofs`.
- Testes: `bash pacotes/uuid/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-uuid-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Uso

`uuid_v4()`, `uuid_v7()` e `uuid_valida(s)`. Os v7 de um processo saem sempre crescentes, inclusive dentro do mesmo milissegundo (sem trava: em várias threads, proteja com uma). `uuid_valida` aceita maiúsculas.
