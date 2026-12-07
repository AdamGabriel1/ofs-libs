#!/usr/bin/env bash
# Roda a suite de cada pacote em pacotes/*/tests/run.sh e mostra um resumo. Sai com 1 se algum falhar.
# Usa o ofs do PATH. Algumas suites (websocket, redis) abrem portas em 127.0.0.1.
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
for run in "$root"/pacotes/*/tests/run.sh; do
    pkg="$(basename "$(dirname "$(dirname "$run")")")"
    if bash "$run" >"${TMPDIR:-/tmp}/ofs-suite-$pkg.log" 2>&1; then
        echo "PASS $pkg"
    else
        echo "FAIL $pkg (log: ${TMPDIR:-/tmp}/ofs-suite-$pkg.log)"
        fail=1
    fi
done
exit $fail
