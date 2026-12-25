# semver

Versoes e faixas semver (MAJOR.MINOR.PATCH, ^, ~, comparadores).

- Código: `lib/`. Entrada: `lib/semver.ofs`.
- Testes: `bash pacotes/semver/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

Compara versões e avalia faixas como `^0.1.0` e `>=1.2.0 <2.0.0`. Usado para resolver dependências do Quarry.

## Limites

Operador colado à versão (`>=1.2.0`). Espaço entre operador e versão (`>= 1.2.0`) é rejeitado: a faixa não casa. Número com mais de 18 dígitos é rejeitado (não cabe em `stone` sem estouro).

Pre-release é comparado identificador por identificador. Zero à esquerda em número (`01.2.3`, `1.0.0-01`) e identificador vazio são rejeitados; o conteúdo do build (`+...`) não é validado além de não ser vazio.

Licença: Apache 2.0 (`LICENSE`).

## Pre-release em faixas

`2.0.0-rc.1` não casa `^1.0.0` nem `*`: uma versão com pre-release só casa se a faixa citar um pre-release do mesmo número (`>=2.0.0-rc.1`).
