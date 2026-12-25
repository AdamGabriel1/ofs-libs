# toml

Subconjunto de TOML para ofs.claim e configs simples.

- Código: `lib/`. Entrada: `lib/toml.ofs`.
- Testes: `bash pacotes/toml/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

Lê `[secao]`, `chave = valor`, comentários e listas simples em arrays paralelos (`toml_parse`, `toml_get`, `toml_tem`, `toml_lista`).

`toml_get` devolve `""` tanto para chave ausente quanto para valor vazio (`""`); use `toml_tem` para distinguir.

## Limites

Texto entre aspas simples ou duplas, sem escapes. Sem chaves com ponto, tabelas em array, escapes dentro de aspas e multilinha.
Valor cru (sem aspas, ex.: `12`, `[1, 2`) não é validado. Itens vazios em `toml_lista` (`""`) são descartados.

Licença: Apache 2.0 (`LICENSE`).
