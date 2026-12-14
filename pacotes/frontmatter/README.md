# frontmatter

Separa o bloco inicial de metadados delimitado por `---` do corpo Markdown. Devolve (metadados, corpo).

**Fora do registro.** Este pacote não está em `registry.json`, não tem release publicada e não tem versão
publicada. Estado: rascunho em `pacotes/frontmatter/`, versão 0.1.0 só no `ofs.claim`.

- Código: `lib/frontmatter.ofs`. Testes: `bash pacotes/frontmatter/tests/run.sh`.
- Dependência: `yaml` ^0.1.0 (pacote do acervo, `pacotes/yaml`). Os metadados são lidos por `yaml_parse`.

## Uso

```
attach {F:lib/frontmatter.ofs}

forge corpo: Array<obsidian> = [];
forge chaves: Array<obsidian> = [];
forge valores: Array<obsidian> = [];
forge r: stone = frontmatter_separa("---\ntitulo: Ola\n---\n# Corpo\n", corpo, chaves, valores);
// r == 1; yaml_get(chaves, valores, "titulo") == "Ola"; corpo[0] == "# Corpo\n"
```

- `frontmatter_separa(texto, corpo, chaves, valores) -> stone`: preenche `corpo[0]` com o corpo e
  `chaves`/`valores` com os metadados (os três arrays são esvaziados antes, como em `yaml_parse`).
- Leitura dos metadados: `yaml_get(chaves, valores, chave)` e `yaml_tem(chaves, chave)`, do pacote `yaml`.
  Chaves aninhadas usam `.` (`tags.0`, `tags.1`).

### Códigos de retorno

| Retorno | Significado |
|---|---|
| `0` | Sem bloco inicial. `corpo[0]` é o texto inteiro, metadados vazios. |
| `N >= 1` | Bloco lido, com N pares de metadados. `corpo[0]` é o resto depois da linha de fechamento. |
| `-1` | Bloco sem `---` de fechamento. Erro. `corpo` fica vazio. |
| `-(L+1)` | Erro de sintaxe YAML na linha L do bloco (L a partir de 1). `corpo` fica vazio. |
| `-2` | Também quando o bloco passa de 1 MiB (o `yaml_parse` devolve `-1` sem dizer a linha). |

Em qualquer erro, os arrays de metadados ficam com conteúdo parcial.

## Regras

- O bloco abre só se a primeira linha for `---` (espaços e CR nas pontas são ignorados).
- Fecha na primeira linha seguinte que seja só `---`. Um `---` no corpo, depois do fechamento, não conta.
- Fechamento sem `\n` final é aceito: o corpo sai vazio.
- CRLF: a linha de fechamento pode ter CR. O corpo sai exatamente como veio, com CRLF.
- O bloco de metadados segue o subconjunto do `yaml`: sem âncoras, tags, blocos `|`/`>`, aspas simples,
  estilo de fluxo `[]`/`{}`, nem documentos múltiplos. Nada disso é aceito nem interpretado.

## Não suportado

- BOM UTF-8 no início do arquivo: a primeira linha vira `﻿---` e o bloco não é reconhecido.
  shortcut: BOM não tratado, subir se os arquivos de origem tiverem BOM.
- Serialização (escrever o bloco de volta). Só leitura.
- Tipos: os valores dos metadados são texto, como no `yaml`.

## Origem

Sem código copiado de outro pacote. O parser de metadados é o `yaml` do acervo (Apache 2.0).
