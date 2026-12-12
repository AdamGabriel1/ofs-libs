# sqlite

Cliente sqlite para uso local e testes. Complementa o `sqlcli` (que só lê com SELECT): aqui a biblioteca abre o banco, executa SQL e consulta com parâmetros vinculados.

- Código: `lib/sqlite.ofs`.
- Testes: `bash pacotes/sqlite/tests/run.sh` roda cada `test_*.ofs` com `ofs run` e exige pelo menos uma checagem `PASS` sem nenhuma `FAIL`.
- Dependências: nenhum pacote. Usa o módulo embutido `attach {sqlite}` (o mesmo que `migra` e `sqlcli` usam) e o `map` da stdlib do ofs.

## Dependência externa

O módulo `sqlite` liga às funções `sqlite3_*` da **libsqlite3 do sistema** (`/usr/lib/libsqlite3.so`). Não há binário `sqlite3` no caminho de execução. Em máquina sem a biblioteca, `sqlite_disponivel()` devolve `false` e `sqlite_abre` devolve `null`.

## API

```
attach {F:caminho/pacotes/sqlite/lib/sqlite.ofs}

forge db: *stone = sqlite_abre(":memory:");   // ou um caminho de arquivo; null se falhar
forge p: Array<obsidian> = [];
ofs_array_push(p, "ana");
forge r: SqliteRes = sqlite_executa(db, "INSERT INTO pessoas (nome) VALUES (?)", p);
forge c: SqliteRes = sqlite_consulta(db, "SELECT id, nome FROM pessoas WHERE nome = ?", p);
// c.ok, c.erro, c.linhas: Array<Map<obsidian, obsidian>>, uma Map por linha (coluna -> valor)
sqlite_fecha(db);
```

- `sqlite_disponivel() -> bool`
- `sqlite_abre(caminho) -> *stone` (null se não abrir)
- `sqlite_fecha(db)`
- `sqlite_erro(db) -> obsidian` (mensagem do último erro da conexão)
- `sqlite_executa(db, sql, params) -> SqliteRes`: sem linhas de retorno.
- `sqlite_consulta(db, sql, params) -> SqliteRes`: linhas em `linhas`.
- `SqliteRes { ok, erro, linhas }`: `erro` traz a mensagem do sqlite (ex.: `no such table: x`).

## Limitações (shortcuts)

- Uma instrução por chamada: `;` fora de literal, comentário `--` ou `/* */` é recusado antes do `prepare` (inclui `;` final de uma instrução só). Para várias instruções, use `sqlite.exec` direto ou `migra`.
- Parâmetros `?` são sempre vinculados como texto. Inteiro vira `'1'`; comparações com coluna INTEGER funcionam por afinidade do sqlite.
- Coluna NULL volta como `""`. Não há como distinguir NULL de texto vazio.
- Sem contagem de `?`: se faltar parâmetro, o `?` restante fica NULL sem erro. Sobrar parâmetro dá erro.
- Nomes de coluna repetidos (`SELECT 1 AS a, 2 AS a`): o último valor vence no mapa.
- Sem transação explícita nem lock entre processos; use um processo por banco.
