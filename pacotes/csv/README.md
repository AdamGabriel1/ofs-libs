# csv

Leitura e escrita de CSV (RFC 4180)

- Código: `lib/`. Entrada: `lib/csv.ofs`.
- Testes: `bash pacotes/csv/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-csv-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Funções

| Função | Devolve |
| --- | --- |
| `csv_parse(texto, sep, campos, tamanhos)` | `CsvRes { ok, linhas, erro_linha }`; preenche `campos` (plano) e `tamanhos` (campos por linha) |
| `csv_linha(campos, sep)` | uma linha escrita, sem quebra final; campos com `sep`, aspa, `\n` ou `\r` vão entre aspas |
| `csv_escapa(campo, sep)` | um campo escapado |

`sep` é o código ASCII do separador (ex.: `44` para `,`, `59` para `;`). Em `csv_linha`, o separador precisa ser ASCII imprimível (32 a 126).

Entrada inválida (aspa sem fechar ou texto depois da aspa de fechamento) devolve `ok = false` e a linha do erro em `erro_linha`.
