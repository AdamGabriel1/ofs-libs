#!/usr/bin/env bash
# Suite do frontmatter. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# frontmatter depende de yaml (attach {yaml}): a lib do yaml precisa estar no caminho de busca.
export OFS_LIB_PATH="$here/../../yaml/lib${OFS_LIB_PATH:+:$OFS_LIB_PATH}"
suite_padrao_tests "$here"
