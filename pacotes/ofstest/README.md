# ofstest

Harness de testes em OFS com PASS/FAIL e resumo.

- Código: `lib/`. Entrada: `lib/ofstest.ofs`.
- Testes: `bash pacotes/ofstest/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

Chame `ofstest_iniciar()` no começo. Depois use `ofstest_check(nome, bool)`, `ofstest_igual(nome, obtido, esperado)` (textos; mostra esperado e obtido em caso de falha), `ofstest_igual_num(nome, obtido, esperado)` (números) e, no fim, `ofstest_resumo()`, que imprime `TOTAL n FALHAS m` e devolve o número de falhas.

## Limites

Contadores são globais: uma suíte por processo `ofs run`.

Licença: Apache 2.0 (`LICENSE`).
