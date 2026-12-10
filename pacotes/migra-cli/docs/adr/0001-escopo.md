# ADR 0001: escopo do migra-cli

## Status

Aceito.

## Contexto

`migra` 0.1.0 só aplicava migrações `up`. Para uma linha de comando que também reverte e lista, o `migra` ganhou `down`, `migra_reverte` e `migra_lista` na 0.2.0, sem mudar `migra_aplica`. O `sqlcli` já lê migrações de arquivo com `--migracoes=ARQUIVO`.

## Decisão

- Subcomandos: `aplicar`, `reverter --alvo=N`, `listar`, `ajuda`. Sem subcomando novo.
- Banco por `--db=CAMINHO`. Migrações por `--migracoes=ARQUIVO`, no mesmo formato de blocos `---` do `sqlcli`, com `-- down` opcional por bloco.
- Formato do arquivo (decidido): blocos separados por uma linha `---`; o bloco N é a versão N; dentro do bloco, uma linha `-- down` separa o SQL de reversão. Sem `-- down`, a versão não pode ser revertida. Exemplo válido, testado em `tests/test_migra_cli.ofs`:

  ```
  CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT);
  ---
  CREATE TABLE pedidos (id INTEGER PRIMARY KEY);
  -- down
  DROP TABLE pedidos;
  ```

- Todos os subcomandos exigem o arquivo do `--db` já existente: sem ele, saem com 2 (`ERRO banco inexistente`) e não criam o arquivo. Banco novo é criado antes, fora da CLI.
- Códigos de saída: 0 ok, 1 erro de banco ou migração, 2 uso.
- Saída em texto simples, sem JSON.
- Dependências: `migra ^0.2.0` (precisa de `migra_reverte`) e `cli ^0.1.0`.

## Consequências

- Quem usa só `aplicar` continua com a mesma semântica de `migra_aplica`.
- Sem lock entre processos e sem criação de comando de geração de migração: ficam para depois, se alguém precisar.
- `sqlcli` continua em `migra ^0.1.0` e não resolve para 0.2.0 até ser atualizado (fora deste pacote).
