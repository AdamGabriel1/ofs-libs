# cli

Leitura de argumentos de linha de comando.

- Código: `lib/`. Entrada: `lib/cli.ofs`.
- Testes: `bash pacotes/cli/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

`cli_parse` separa opções `--nome=valor`, flags `--x` e `-abc`, e posicionais; `cli_opcao` e `cli_tem` consultam.

## Limites

Sem `--nome valor` com espaço e sem subcomandos.

Licença: Apache 2.0 (`LICENSE`).
