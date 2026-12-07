# ofstest

Harness de testes em OFS com PASS/FAIL e resumo.

- Código: `lib/`. Entrada: `lib/ofstest.ofs`.
- Testes: `bash pacotes/ofstest/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

Checagens `ofstest_check`, `ofstest_igual` (mostra esperado e obtido) e `ofstest_resumo`.

## Limites

Contadores são globais: uma suíte por processo `ofs run`.

Licença: Apache 2.0 (`LICENSE`).
