# glob

Casamento de caminho com padrão glob e listagem de arquivos por padrão.

- Código: `lib/`. Entrada: `lib/glob.ofs`.
- Testes: `bash pacotes/glob/tests/run.sh`.
- Estado: beta, sem publicação no registro.

## Uso

- `glob_match(padrao, caminho)`: casa o caminho inteiro com o padrão.
- `glob_list(pasta, padrao)`: caminhos relativos (com `/`) dos arquivos de `pasta` que casam, em ordem. Usa `fs.walk`.

Curingas:

- `*` casa qualquer sequência de caracteres, sem cruzar `/`.
- `**` cruza pastas. `**/` também casa zero pastas (`**/*.ofs` casa `a.ofs`).
- `?` casa um caractere, que não pode ser `/`.

## Limites

Sem classes `[..]` nem alternativas `{a,b}`. Caminhos não são normalizados (`./x` não casa `x`). Padrões com muitos `**` usam backtracking sem memória (ver `shortcut` em `lib/glob.ofs`).

Licença: Apache 2.0 (`LICENSE`).
