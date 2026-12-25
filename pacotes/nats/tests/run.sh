#!/usr/bin/env bash
# Suite do nats. Sobe tests/servidor_falso.py em 127.0.0.1, em portas livres escolhidas pelo sistema. Nao usa a internet.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
dir="$(mktemp -d)"
python3 "$here/servidor_falso.py" "$dir/portas" &
srv=$!
trap 'kill "$srv" 2>/dev/null; wait "$srv" 2>/dev/null; rm -rf "$dir"' EXIT
for _ in $(seq 1 100); do [ -s "$dir/portas" ] && break; sleep 0.1; done
if [ ! -s "$dir/portas" ]; then echo "FAIL servidor_falso.py nao subiu"; exit 1; fi
read -r NATS_PORTA NATS_PORTA_TLS < <(cat "$dir/portas"; echo)
export NATS_PORTA NATS_PORTA_TLS
fail=0
suite_padrao_tests "$here" || fail=1
if ofs check "$here/../exemplos/uso.ofs" >"$dir/check" 2>&1; then echo "PASS exemplo compila"; else cat "$dir/check"; echo "FAIL exemplo nao compila"; fail=1; fi
exit $fail
