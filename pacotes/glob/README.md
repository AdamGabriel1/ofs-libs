# glob

Casamento de caminho com padrão glob e listagem de arquivos por padrão.

- Código: `lib/`. Entrada: `lib/glob.ofs`.
- Testes: `bash pacotes/glob/tests/run.sh`.
- Estado: beta, publicado no Quarry (versão 0.1.0).

## Uso

- `glob_match(padrao, caminho)`: casa o caminho inteiro com o padrão.
- `glob_list(pasta, padrao)`: caminhos relativos (com `/`) dos arquivos de `pasta` que casam, em ordem. Usa `fs.walk`.

Curingas:

- `*` casa qualquer sequência de caracteres, sem cruzar `/`.
- `**` cruza pastas. `**/` também casa zero pastas (`**/*.ofs` casa `a.ofs`).
- `?` casa um caractere, que não pode ser `/`.

## Limites

Sem classes `[..]` nem alternativas `{a,b}`. Caminhos não são normalizados (`./x` não casa `x`). `glob_list` não entra em pastas com link simbólico (herdado de `fs.walk`). Padrões com muitos `*` ou `**` usam backtracking sem memória (ver `shortcut` em `lib/glob.ofs`). No pior caso o custo cresce com n^k, em que k é o número de curingas e n o tamanho do caminho: padrões como `*a*a*a*a*a*b` contra um caminho longo sem `b` ficam lentos (medido: 8 `*` contra 22 caracteres levou cerca de 18 s, incluindo a inicialização do `ofs`). Limite conhecido, não corrigido: não use padrões de entrada não confiável com muitos curingas.

## Dependências da stdlib (pendente: L1)

Não compila com a stdlib instalada. Funções `fs.*` ausentes em `stdlib/fs.ofs`:

- `lib/glob.ofs`: `fs.join`, `fs.walk` (usada por `glob_list`).
- `tests/test_glob.ofs`: `fs.temp_dir`, `fs.mkdir_all`, `fs.join`, `fs.remove_all`.

Só `glob_list` depende de L1; `glob_match` não usa fs.
Teste que liga quando L1 entrar: `bash pacotes/glob/tests/run.sh`.

Licença: Apache 2.0 (`LICENSE`).

## Custo

`?` casa um caractere UTF-8 inteiro. O casamento lembra as posições que já falharam, então muitos `*` não explodem o tempo.
