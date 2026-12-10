# ADR 0001: escopo do migra-cli

## Status

Aceito.

## Contexto

`migra` 0.1.0 só aplicava migrações `up`. Para uma linha de comando que também reverte e lista, o `migra` ganhou `down`, `migra_reverte` e `migra_lista` na 0.2.0, sem mudar `migra_aplica`. O `sqlcli` já lê migrações de arquivo com `--migracoes=ARQUIVO`.

## Decisão

- Subcomandos: `aplicar`, `reverter --alvo=N`, `listar`, `ajuda`. Sem subcomando novo.
- Banco por `--db=CAMINHO`. Migrações por `--migracoes=ARQUIVO`, no mesmo formato de blocos `---` do `sqlcli`, com `-- down` opcional por bloco.
- Códigos de saída: 0 ok, 1 erro de banco ou migração, 2 uso.
- Saída em texto simples, sem JSON.
- Dependências: `migra ^0.2.0` (precisa de `migra_reverte`) e `cli ^0.1.0`.

## Consequências

- Quem usa só `aplicar` continua com a mesma semântica de `migra_aplica`.
- Sem lock entre processos e sem criação de comando de geração de migração: ficam para depois, se alguém precisar.
- `sqlcli` continua em `migra ^0.1.0` e não resolve para 0.2.0 até ser atualizado (fora deste pacote).
