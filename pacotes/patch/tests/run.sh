#!/usr/bin/env bash
# Suite do patch. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# patch depende de diff (attach {diff}): a lib do diff precisa estar no caminho de busca.
export OFS_LIB_PATH="$here/../../diff/lib${OFS_LIB_PATH:+:$OFS_LIB_PATH}"
suite_padrao_tests "$here"
