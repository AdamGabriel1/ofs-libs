# toml

Subconjunto de TOML para ofs.claim e configs simples.

- Código: `lib/`. Entrada: `lib/toml.ofs`.
- Testes: `bash pacotes/toml/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

Lê `[secao]`, `chave = valor`, comentários e listas simples em arrays paralelos (`toml_parse`, `toml_get`, `toml_lista`).

## Limites

Sem chaves com ponto, tabelas em array, escapes dentro de aspas e multilinha.

Licença: Apache 2.0 (`LICENSE`).
