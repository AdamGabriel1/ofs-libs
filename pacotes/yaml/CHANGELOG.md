# Changelog — yaml

## Não publicado

- Erro no fim do texto com quebra final aponta a última linha (antes apontava uma a mais).
- Aspa dupla solta em escalar plano e valor plano com `- ` ou `? ` passam a ser erro.
- `yaml_parse` esvazia os arrays de saída antes de ler, então podem ser reusados.
- Limites fixos: 1 MiB, profundidade 64, 10000 pares.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `yaml_parse`, `yaml_get`, `yaml_tem` para um subconjunto de YAML (mapas por indentação, listas com `- `, escalares entre aspas ou planos, comentários).
- Erros devolvem `-N` com a linha N, como o `toml`.
