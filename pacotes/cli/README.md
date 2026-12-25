# cli

Leitura de argumentos de linha de comando.

- Código: `lib/`. Entrada: `lib/cli.ofs`.
- Testes: `bash pacotes/cli/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

`cli_parse` separa opções `--nome=valor`, flags `--x` e `-abc`, e posicionais; `cli_opcao` e `cli_tem` consultam.

## Limites

Sem `--nome valor` com espaço e sem subcomandos.

Em `-abc`, cada caractere vira flag, inclusive `=` e dígitos: `-n=5` e `-x5` não dão valor. Para valor use `--nome=valor`. `--=x` (sem nome) vai para posicionais.

Licença: Apache 2.0 (`LICENSE`).

## Arrays do chamador

`cli_parse` só acrescenta: passe arrays novos a cada leitura. Flags curtas acentuadas (`-é`) ficam inteiras.
