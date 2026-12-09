# sqlcli

CLI mínimo para rodar uma consulta SELECT em um banco sqlite, aplicando antes as migrações (pacote `migra`).

- Código: `lib/sqlcli.ofs` (biblioteca) e `sqlcli.ofs` (entrada da linha de comando).
- Testes: `bash pacotes/sqlcli/tests/run.sh` (usa `ofs test`, que compara a saída com `tests/test_sqlcli.expected`).
- Dependências: `pacotes/migra/lib/migra.ofs` e `pacotes/cli/lib/cli.ofs`, por `attach {F:...}`.

## Uso

Rode a partir de `ofs-libs`:

```
ofs run pacotes/sqlcli/sqlcli.ofs -- banco.db "SELECT id, nome FROM pessoas ORDER BY id" --migracoes=migracoes.sql
```

- `--` é consumido pelo `ofs run`; sem ele o resultado é o mesmo.
- Saída: uma linha por registro, colunas separadas por `|`. Exemplo: `1|ana`.
- Código de saída: `0` ok; `1` erro de SQL ou de migração; `2` uso incorreto ou arquivo de migrações inexistente.
- Sem `--migracoes`, o banco é só aberto e consultado.

Como o ofs 3.0.11 entrega os argumentos: `process.args()` devolve `[caminho do ofscc, args do usuário...]`, e o `sqlcli.ofs` descarta o primeiro item.

### Arquivo de migrações

Blocos de SQL separados por uma linha `---`. Cada bloco é uma versão, aplicada em ordem (a versão N é o bloco N), em transação, pelo `migra`. Versões já aplicadas são puladas.

```
CREATE TABLE pessoas (id INTEGER PRIMARY KEY, nome TEXT);
INSERT INTO pessoas (nome) VALUES ('ana'), ('bruno');
---
INSERT INTO pessoas (nome) VALUES ('carla');
```

## Decisão: validação da consulta

- Aceita só uma instrução que comece com `SELECT` (sem diferença de maiúsculas), e recusa qualquer `;`.
- Mudança de esquema (CREATE, ALTER, DROP, INSERT, UPDATE, DELETE, PRAGMA...) só entra por migração. Quem quer mudar o esquema escreve um bloco em `--migracoes`.
- A verificação é textual. Não é um modo somente leitura do sqlite. Um `SELECT` que chame uma função com efeito colateral não é bloqueado.

## Limitações

- Sem `;` mesmo dentro de string literal: `SELECT ';'` é recusado.
- Sem leitura de SELECT com espaço antes da palavra (`"  SELECT ..."` é recusado).
- Só uma consulta por execução, sem parâmetros.
- Sem lock entre processos (herdado do `migra`): use um processo por banco.
- Valores são impressos como texto (`col_text`), sem cabeçalho de colunas.
- Depende de `libsqlite3` instalada (`sqlite.available()`).
