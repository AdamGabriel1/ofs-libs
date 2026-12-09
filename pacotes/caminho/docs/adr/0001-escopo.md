# ADR 0001: escopo da biblioteca caminho

## Status

Aceita.

## Contexto

`glob` e `migra` precisam de operacoes sobre caminhos. `pacotes/glob` tem apenas `fs.join` (builtin de `attach {fs}`) e a logica propria de casamento; nao ha normalizacao nem separacao de nome e extensao. Os pacotes que manipulam caminho hoje o fazem por string.

## Decisao

- Operacoes puras sobre texto, sem I/O: juntar, normalizar, diretorio, arquivo, nome sem extensao e extensao.
- Separador fixo `/`. Caminhos Windows ficam fora de escopo.
- Sem resolucao de links simbolicos nem consulta ao disco.
- Usa apenas builtins de string e array (`ofs_str_*`, `ofs_array_*`).

## Consequencias

- `glob` pode usar `caminho_junta` no lugar de `fs.join` no futuro. Esta tarefa nao altera `glob`.
- Quem precisar de caminhos Windows deve esperar um upgrade ou tratar por fora.
