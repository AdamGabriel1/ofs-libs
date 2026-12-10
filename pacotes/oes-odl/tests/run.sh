#!/usr/bin/env bash
# Suite do oes-odl. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# os testes usam caminhos relativos a esta pasta (../exemplos, ../lib)
cd "$here" || exit 1
suite_padrao_tests "$here"
