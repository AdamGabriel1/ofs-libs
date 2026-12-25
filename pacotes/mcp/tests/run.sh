#!/usr/bin/env bash
# Suite do mcp. conversa.py faz o papel do cliente.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0
suite_padrao_tests "$here" || fail=1
timeout 120 python3 "$here/conversa.py" "$here/../exemplos/uso.ofs" || { echo "FAIL conversa por entrada e saida padrao"; fail=1; }
exit $fail
