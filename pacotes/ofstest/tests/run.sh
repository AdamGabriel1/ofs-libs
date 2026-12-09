#!/usr/bin/env bash
# Suite do ofstest: a saida tem 2 FAIL de proposito (checagens de falha). Conferidos pelo teste a seguir.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
out="$(cd "$here/.." && OFS_CRYSTALLIZE=0 NO_COLOR=1 ofs run tests/test_ofstest.ofs 2>&1)"
echo "$out"
echo "$out" | grep -q "^PASS booleano verdadeiro$" && echo "$out" | grep -q "^PASS texto igual$" \
  && echo "$out" | grep -q "^PASS numero igual$" && echo "$out" | grep -q "^FAIL falha esperada aparece como FAIL (esperado 'y', obteve 'x')$" \
  && echo "$out" | grep -q "^TOTAL 5 FALHAS 2$" && echo "PASS ofstest_contrato" || { echo "FAIL ofstest_contrato"; exit 1; }
