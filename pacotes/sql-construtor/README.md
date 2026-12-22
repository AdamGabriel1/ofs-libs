# sql-construtor

Monta comandos SQL com os valores sempre em parâmetros, nunca dentro do texto. Usa `?` para os pacotes `sqlite` e `sqlcli`, ou `$1` para o `postgres`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {sql_construtor}`.

```ofs
attach {F:../lib/sql_construtor.ofs}

core main() {
    forge q: Sql = sql_seleciona("livros", ["titulo", "ano"]);
    sql_onde(q, "ano", ">=", "1900");
    sql_ordena(q, "ano", true);
    sql_limita(q, 10);
    echo(sql_texto(q));
    cycle (v in sql_valores(q)) { echo("valor: " + v); }
    // com o pacote sqlite: sqlite_consulta(db, sql_texto(q), sql_valores(q))
}
```

## API

| Função | O que faz |
|---|---|
| `sql_nome(nome: obsidian) -> obsidian` | Nome conferido e entre aspas: tabela.coluna vira "tabela"."coluna". |
| `sql_seleciona(tabela: obsidian, colunas: Array<obsidian>) -> Sql` | SELECT das colunas. Aceita "*", nomes e count, sum, avg, min e max de uma coluna. Lista vazia = "*". |
| `sql_insere(tabela: obsidian, colunas: Array<obsidian>, valores: Array<obsidian>) -> Sql` | INSERT de uma linha: colunas e valores na mesma ordem. |
| `sql_atualiza(tabela: obsidian) -> Sql` | UPDATE. Acrescente os valores com sql_troca e o filtro com sql_onde. |
| `sql_apaga(tabela: obsidian) -> Sql` | DELETE. Precisa de filtro ou de sql_tudo. |
| `sql_troca(q: Sql, coluna: obsidian, valor: obsidian) -> void` | Novo valor de uma coluna, no UPDATE. |
| `sql_troca_nulo(q: Sql, coluna: obsidian) -> void` | Grava NULL na coluna, no UPDATE. |
| `sql_onde(q: Sql, coluna: obsidian, op: obsidian, valor: obsidian) -> void` | Condicao ligada por AND ao que ja existe. `op`: = <> < <= > >= LIKE ou NOT LIKE. |
| `sql_ou(q: Sql, coluna: obsidian, op: obsidian, valor: obsidian) -> void` | Condicao ligada por OR a tudo que ja existe: "a AND b", depois OR c, da "(a AND b) OR c". |
| `sql_nulo(q: Sql, coluna: obsidian, nulo: bool = true) -> void` | A coluna e (ou, com `nulo` = false, nao e) NULL. |
| `sql_em(q: Sql, coluna: obsidian, valores: Array<obsidian>) -> void` | A coluna esta na lista. Lista vazia nao encontra nada. |
| `sql_junta(q: Sql, tabela: obsidian, a: obsidian, b: obsidian, externa: bool = false) -> void` | JOIN com outra tabela por igualdade de colunas. `externa` = true vira LEFT JOIN. |
| `sql_agrupa(q: Sql, coluna: obsidian) -> void` | GROUP BY. |
| `sql_ordena(q: Sql, coluna: obsidian, decrescente: bool = false) -> void` | ORDER BY. Pode repetir para desempatar. |
| `sql_limita(q: Sql, n: stone, pula: stone = 0) -> void` | No maximo `n` linhas, depois de pular `pula`. |
| `sql_tudo(q: Sql) -> void` | Autoriza UPDATE ou DELETE sem filtro, que alcanca a tabela inteira. |
| `sql_retorna(q: Sql, coluna: obsidian) -> void` | RETURNING: devolve colunas das linhas gravadas (SQLite 3.35+ e PostgreSQL). |
| `sql_texto(q: Sql, estilo: obsidian = "?") -> obsidian` | Texto do comando. `estilo` "?" (SQLite) ou "$" ($1, $2..., PostgreSQL). UPDATE ou DELETE sem filtro nem sql_tudo e erro (quake). |
| `sql_valores(q: Sql) -> Array<obsidian>` | Valores na ordem dos "?" do texto. |

Tipos:

```ofs
monolith Sql { tipo: obsidian  tabela: obsidian  colunas: Array<obsidian>  juncoes: obsidian  sets: obsidian  filtro: obsidian  grupo: obsidian  ordem: obsidian  limite: stone  pula: stone  tudo: bool  retorna: obsidian  params: Array<obsidian>  pfiltro: Array<obsidian> }
```

## Notas

- `UPDATE` e `DELETE` sem filtro são recusados, a menos que você chame `sql_tudo`.

## Limites

- Sem subconsultas, `UNION`, `HAVING` nem expressões. Para esses casos, escreva o SQL à mão com parâmetros.
- Nomes de tabela e coluna aceitam só letras sem acento, números e `_`.

## Testes

```bash
bash pacotes/sql-construtor/tests/run.sh
```

## Dependências

Nenhum outro pacote.
