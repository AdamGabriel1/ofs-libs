# ofstest

Harness de testes em OFS com PASS/FAIL e resumo.

- Código: `lib/`. Entrada: `lib/ofstest.ofs`.
- Testes: `bash pacotes/ofstest/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

Checagens `ofstest_check`, `ofstest_igual` (mostra esperado e obtido) e `ofstest_resumo`.

## Limites

Contadores são globais: uma suíte por processo `ofs run`.

Licença: Apache 2.0 (`LICENSE`).
