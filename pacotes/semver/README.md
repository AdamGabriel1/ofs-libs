# semver

Versoes e faixas semver (MAJOR.MINOR.PATCH, ^, ~, comparadores).

- Código: `lib/`. Entrada: `lib/semver.ofs`.
- Testes: `bash pacotes/semver/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

Compara versões e avalia faixas como `^0.1.0` e `>=1.2.0 <2.0.0`. Usado para resolver dependências do Quarry.

## Limites

Pre-release comparado byte a byte, não campo a campo (ver `shortcut` em `lib/semver.ofs`).

Licença: Apache 2.0 (`LICENSE`).
