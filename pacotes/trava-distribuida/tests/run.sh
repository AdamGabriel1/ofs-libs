#!/usr/bin/env bash
# Suite do trava-distribuida. Sobe tests/servidor_falso.py em 127.0.0.1, numa porta livre escolhida pelo sistema. Nao usa a internet.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
dir="$(mktemp -d)"
python3 "$here/servidor_falso.py" "$dir/porta" &
srv=$!
trap 'kill "$srv" 2>/dev/null; wait "$srv" 2>/dev/null; rm -rf "$dir"' EXIT
for _ in $(seq 1 100); do [ -s "$dir/porta" ] && break; sleep 0.1; done
if [ ! -s "$dir/porta" ]; then echo "FAIL servidor_falso.py nao subiu"; exit 1; fi
export REDIS_PORTA="$(cat "$dir/porta")"
fail=0
suite_padrao_tests "$here" || fail=1
if ofs check "$here/../exemplos/uso.ofs" >"$dir/check" 2>&1; then echo "PASS exemplo compila"; else cat "$dir/check"; echo "FAIL exemplo nao compila"; fail=1; fi
exit $fail
