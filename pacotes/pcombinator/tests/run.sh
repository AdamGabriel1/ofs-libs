#!/usr/bin/env bash
# Suite da fase 4 (pcombinator). Padrao de ofs-fase3/tests/run.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
# Usa o ofs do PATH (/usr/bin/ofs), sem carregar ofs.env (convencao de suite_lib.sh).
fail=0
# Total de checagens esperado por arquivo: um arquivo que para no meio nao passa.
declare -A esperado=([test_pc_basico]=15 [test_pc_recursao]=5 [test_pc_repeticao]=9)
for t in "$here"/test_*.ofs; do
    name="$(basename "$t" .ofs)"
    out="$(ofs run "$t" 2>&1)"
    code=$?
    echo "$out"
    npass="$(echo "$out" | grep -c '^PASS ')"
    if [ $code -eq 0 ] && [ -n "${esperado[$name]:-}" ] && [ "$npass" -eq "${esperado[$name]}" ] && ! echo "$out" | grep -q '^FAIL'; then
        echo "PASS $name"
    else
        echo "FAIL $name (exit $code)"
        fail=1
    fi
done
exit $fail
