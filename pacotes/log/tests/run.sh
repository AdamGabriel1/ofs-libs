#!/usr/bin/env bash
# Suite do pacote. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
rc=0
suite_padrao_tests "$here" || rc=1
bash "$here/test_logsum.sh" || rc=1
exit $rc
