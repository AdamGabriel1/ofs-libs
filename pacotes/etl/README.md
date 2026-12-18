# etl

Pipeline de extração, transformação e carga em etapas declaradas. Compõe `csv` (leitura), `json` (validação da saída) e `sqlcli` (carga em sqlite). Não reimplementa nenhum parser.

- Código: `lib/etl.ofs`.
- Testes: `bash pacotes/etl/tests/run.sh`.
- Dependências (`[deps]` no `ofs.claim`): `csv`, `json`, `sqlcli`, ligadas por `attach {F:../../<pacote>/lib/...}`, como o `jsonl` faz com `json`.
- Estado: beta.

## Uso

```
attach {F:lib/etl.ofs}
forge p: Array<EtlEtapa> = [];
ofs_array_push(p, etl_csv(texto, 44));          // extrai (sempre a primeira)
ofs_array_push(p, etl_filtra("cidade", "Rio"));  // transforma: linhas com coluna == valor
ofs_array_push(p, etl_renomeia("idade", "anos")); // transforma: troca o nome de uma coluna
ofs_array_push(p, etl_json());                   // carrega: texto JSON em r.saida
forge r: EtlRes = etl_executa(p);
if (!r.ok) { echo("etapa " + ofs_stone_to_obsidian(r.etapa) + " (" + r.nome + "): " + r.erro); }
```

Carga para sqlite: `etl_sqlite(caminho, tabela)` (no lugar de `etl_json()`, também última).

## Regras

- Primeira etapa: `csv`. `csv` só aparece nela.
- `json` e `sqlite` (carga) só valem como última etapa.
- Valores são texto. O JSON tem só strings, na ordem das colunas do CSV.
- `EtlRes`: `ok`; se falhou, `etapa` (1 a N), `nome` (tipo da etapa), `erro` (mensagem). `saida` traz o JSON da etapa `json`.

## Limites

- Tabela inteira em memória; sem leitura por partes, sem paralelismo, sem agendamento.
- Carga sqlite usa o `sqlcli`: o banco recebe a migração (CREATE TABLE + INSERTs) pelo `migra`. Rodar de novo com o mesmo arquivo não reinsere (o histórico do migra já tem as versões). Os erros e o `COUNT` saem no stdout do `sqlcli`, e a etapa só diz que falhou.
- Colunas da carga sqlite são `TEXT`.
- Só `filtra` (igualdade) e `renomeia`. Não há cálculo nem junção.
