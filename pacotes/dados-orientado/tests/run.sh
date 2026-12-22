#!/usr/bin/env bash
# Suite do dados-orientado. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
suite_padrao_tests "$here"
