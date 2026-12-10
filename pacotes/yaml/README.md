# yaml

Subconjunto de YAML para stone: mapas por indentação, listas com `- `, escalares e comentários. Complementa `toml` e `ini`.

- Código: `lib/yaml.ofs`. Testes: `bash tests/run.sh`.
- Decisão de escopo: `docs/adr/0001-escopo-subconjunto.md`.

## Uso

```
attach {F:lib/yaml.ofs}

forge chaves: Array<obsidian> = [];
forge valores: Array<obsidian> = [];
forge n: stone = yaml_parse("nome: regex\ndeps:\n  - alpha\n  - beta\n", chaves, valores);
// n == 3; yaml_get(chaves, valores, "deps.1") == "beta"
```

- `yaml_parse(texto, chaves, valores)`: preenche os arrays (passe arrays vazios). Devolve o número de pares ou `-N` se a linha N tem erro.
- `yaml_get(chaves, valores, chave)`: valor da chave completa, ou `""` se ausente.
- `yaml_tem(chaves, chave)`: `bool`.

Chaves completas juntam os níveis com `.`. Itens de lista usam o índice: `deps.0`, `deps.1`.

## Suportado

- Mapas aninhados com indentação de espaços.
- Listas de escalares, como filhas de uma chave ou na raiz.
- Escalares planos e entre aspas duplas (sem escapes dentro das aspas).
- Comentários `#` no início da linha ou depois de espaço, fora de aspas.

## Não suportado (erro com linha)

- Mapas dentro de listas (`- chave: valor`).
- Lista no mesmo nível da chave (`chave:` seguido de `- item` sem recuo).
- Estilo de fluxo `[...]` e `{...}`.
- Âncoras (`&`, `*`), tags (`!`), blocos de texto `|` e `>`.
- Aspas simples, escapes dentro de aspas e aspas dentro de aspas.
- Documentos múltiplos (`---`).
- Tabs na indentação.
- Chave com `.` (ambígua na saída plana).
- Chave sem valor e sem filhos (erro, em vez de sumir).

## Limites

- Escalares não são tipados: `true` e `12` ficam como texto.
- Erro no fim do texto (chave aberta sem filhos) aponta a última linha.
- Sem dependências: usa só as funções nativas `ofs_str_*` e `ofs_array_*`.
