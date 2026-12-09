# ADR 0001: escopo do pacote sqlite

## Contexto

`migra` aplica migrações e `sqlcli` roda SELECT, mas nenhum dos dois oferece uma API geral para executar SQL e ler linhas como dados. Falta um cliente para uso local e testes.

## Decisão

1. Reutilizar o mecanismo já usado por `migra` e `sqlcli`: `attach {sqlite}` (funções `sqlite.*` ligadas à libsqlite3 do sistema). Não se cria binário, processo nem wrapper de linha de comando.
2. A dependência externa é a libsqlite3 instalada. Ela é documentada no README e checada por `sqlite_disponivel()`.
3. Valores entram por parâmetros `?` vinculados com `sqlite.bind_text`. Nunca por concatenação no SQL.
4. Linhas são `Map<obsidian, obsidian>` da stdlib. Chaves e valores são copiados antes do `finalize`, porque o texto do sqlite é liberado nesse ponto.
5. Escopo mínimo: sem migrações (já estão em `migra`), sem validação de SELECT (já está em `sqlcli`), sem tipos além de texto.

## Consequências

- Não há dependência de outros pacotes do repositório.
- Parâmetros só texto e NULL virando `""` são limites conhecidos; sobem para uma versão futura se houver uso que exija.
- A API do módulo `sqlite` não expõe contagem de `?`, então faltar parâmetro não dá erro.
