# sqlcli

CLI mínimo para rodar uma consulta SELECT em um banco sqlite, aplicando antes as migrações (pacote `migra`).

- Código: `lib/sqlcli.ofs` (biblioteca) e `sqlcli.ofs` (entrada da linha de comando).
- Testes: `bash pacotes/sqlcli/tests/run.sh` roda cada `test_*.ofs` e compara a saída com o `.expected` ao lado. Diferença falha com exit 1 e imprime o diff.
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

- Aceita só uma instrução que comece com `SELECT` (sem diferença de maiúsculas). Um `;` fora de literal entre aspas simples ou duplas é recusado; dentro de aspas (`SELECT 'a;b'`) é aceito. `''` dentro de string é tratado como aspa escapada.
- Mudança de esquema (CREATE, ALTER, DROP, INSERT, UPDATE, DELETE, PRAGMA...) só entra por migração. Quem quer mudar o esquema escreve um bloco em `--migracoes`.
- Camada 2: depois das migrações, a conexão recebe `PRAGMA query_only = ON` antes de rodar o SELECT. Com isso o sqlite recusa qualquer escrita (`attempt to write a readonly database`), mesmo que a checagem textual deixasse passar. Não há como montar um SELECT que escreva por essa API (`prepare` compila só a primeira instrução e SELECT não escreve), então o teste de `query_only` chama `sqlcli_imprime` direto com INSERT e DROP, pulando a checagem textual.
- Não há modo somente leitura por arquivo no sqlite; `query_only` é o modo somente leitura desta ferramenta, ativo só durante a consulta (as migrações escrevem antes).
- A checagem textual é uma barreira a mais, não a garantia: a garantia é o `query_only`.
- Comentários SQL são ignorados pela checagem de `;`: `--` até o fim da linha e `/* ... */`. Aspas e `;` dentro deles não contam. Assim `SELECT 1 -- it's fine` e `SELECT 1 /* ; */` rodam, e `SELECT 1 -- x` seguido de `; DELETE ...` em outra linha é recusado.

## Limitações

- Sem leitura de SELECT com espaço antes da palavra (`"  SELECT ..."` é recusado).
- Só uma consulta por execução, sem parâmetros.
- Sem lock entre processos (herdado do `migra`): use um processo por banco.
- Valores são impressos como texto (`col_text`), sem cabeçalho de colunas.
- Depende de `libsqlite3` instalada (`sqlite.available()`).
- Arquivo de migrações é lido com `fs.read`, que corta no primeiro byte NUL: migração com NUL é truncada sem aviso. `shortcut: fs.read sem leitura por bytes; upgrade quando houver primitiva.`
- `\r\n` no arquivo de migrações vira `\n` antes de dividir os blocos; `\r` sozinho fica.
- Pendência de republicação: o `ofs.claim` declara `[deps]` `migra` e `cli`, mas o registro não reflete essas dependências. O claim não foi alterado; republicar antes de instalar o pacote de fora do repositório.
