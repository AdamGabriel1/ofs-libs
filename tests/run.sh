#!/usr/bin/env bash
# Suite da fase 4 (pcombinator). Padrao de ofs-fase3/tests/run.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
export PATH="$HOME/.local/bin:$PATH"
if [ -f "$HOME/.local/bin/ofs.env" ]; then set -a; . "$HOME/.local/bin/ofs.env"; set +a; fi
fail=0
for t in "$here"/test_*.ofs; do
    name="$(basename "$t" .ofs)"
    out="$(ofs run "$t" 2>&1)"
    code=$?
    echo "$out"
    npass="$(echo "$out" | grep -c '^PASS ')"
    if [ $code -eq 0 ] && [ "$npass" -ge 1 ] && ! echo "$out" | grep -q "FAIL"; then
        echo "PASS $name"
    else
        echo "FAIL $name (exit $code)"
        fail=1
    fi
done
exit $fail
