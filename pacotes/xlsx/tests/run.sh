#!/usr/bin/env bash
# Suite do xlsx. Criterio e funcoes comuns em ../../../tests/suite_lib.sh. Roda tambem o exemplo do README.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
trap 'rm -f /tmp/vendas-exemplo.xlsx' EXIT
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1
exit $fail
