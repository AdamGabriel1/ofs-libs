#!/usr/bin/env bash
# Suite do sqlcli: `ofs test` compara a saida de cada test_*.ofs com o .expected ao lado.
# OFS_CRYSTALLIZE=0: mesmo cuidado do suite_lib.sh (cache de bibliotecas compiladas do ofs).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
OFS_CRYSTALLIZE=0 NO_COLOR=1 ofs test "$here" < /dev/null
