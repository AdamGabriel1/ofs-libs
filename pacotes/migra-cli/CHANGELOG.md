# Changelog

## 0.1.2

- `aplicar` e `reverter` também exigem `--db` existente: sem o arquivo, saem com 2 (`ERRO banco inexistente`) e não o criam. Antes só o `listar` fazia isso.
- Testes do `aplicar` e do smoke criam o banco antes.

## 0.1.1

- `listar` não cria mais o arquivo do `--db`: sem arquivo, sai com 2 e mostra o erro.
- Smoke test de `reverter --alvo=1` pela linha de comando (`ofs run migra-cli.ofs -- ...`) em `tests/test_migra_cli.ofs`.
- Exemplo de arquivo de migrações da ADR 0001 e do README testado.

## 0.1.0

- Primeira versão: subcomandos `aplicar`, `reverter --alvo=N`, `listar` e `ajuda` sobre migra 0.2.0.
- Arquivo de migrações com blocos separados por `---` e `-- down` opcional por bloco.
