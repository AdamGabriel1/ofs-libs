#!/usr/bin/env bash
# Suite do migra-cli. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
# O smoke de reverter roda o ponto de entrada com ofs run; o teste precisa do caminho absoluto.
export MIGRA_CLI_ENTRY="$here/../migra-cli.ofs"
suite_padrao_tests "$here"
