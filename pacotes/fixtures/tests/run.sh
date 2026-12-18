#!/usr/bin/env bash
# Suite do fixtures. Monta a pasta de fixtures em bash (inclusive arquivo com
# byte 0) e roda o teste OFS. Criterio em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0

fx="$here/fixtures"
rm -rf "$fx"
mkdir -p "$fx"
printf 'linha um\nlinha dois\n' > "$fx/texto.txt"
printf 'acao e cafe'            > "$fx/pequeno.txt"
printf '\x01\x02\xff\xfe'       > "$fx/bytes.bin"      # 4 bytes, sem NUL
printf 'AB\x00CD'               > "$fx/com_nul.bin"    # com byte 0
: > "$fx/vazio.txt"

# a fixture e relativa ao CWD; o teste roda de dentro de tests/
(cd "$here" && suite_padrao_tests "$here") || fail=1

rm -rf "$fx"
exit $fail
