#!/usr/bin/env bash
# Suite do link-codigo. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
# MIN = numero de chk(...) em test_link_codigo.ofs (21).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0
suite_run_test "$here/test_link_codigo.ofs" 21 "$here" || fail=1
exit $fail
