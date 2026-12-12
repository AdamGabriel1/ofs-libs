#!/usr/bin/env bash
# Suite do heap. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# NO_COLOR ausente, vazio e com valor: o teste de ambiente confere a regra em cada modo.
fail=0
for modo in ausente vazio valor; do
    case $modo in
        ausente) unset NO_COLOR ;;
        vazio) export NO_COLOR= ;;
        valor) export NO_COLOR=1 ;;
    esac
    echo "== NO_COLOR $modo"
    suite_padrao_tests "$here" || fail=1
done
exit $fail
