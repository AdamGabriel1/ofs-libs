#!/usr/bin/env bash
# Suite do http_cliente. Criterio por test_*.ofs (suite_padrao_tests): exit 0, nenhuma linha FAIL
# e pelo menos uma linha PASS.
#
# Sobe tests/servidor_falso.ofs em 127.0.0.1 numa porta livre (escolhida aleatoriamente e
# conferida com /dev/tcp) e passa a porta em HTTP_CLIENTE_PORTA. Nenhum teste usa a internet.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

srv_pid=""
cleanup() {
    if [ -n "$srv_pid" ]; then
        kill -- "-$srv_pid" 2>/dev/null
        wait "$srv_pid" 2>/dev/null
    fi
}
trap cleanup EXIT

porta=""
for _ in $(seq 1 50); do
    p=$(( 20000 + RANDOM % 30000 ))
    if ! (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null; then porta=$p; break; fi
done
if [ -z "$porta" ]; then
    echo "FAIL nao achei porta livre em 127.0.0.1"
    exit 1
fi

fail=0
set -m
(cd "$here" && HTTP_CLIENTE_PORTA=$porta exec ofs run servidor_falso.ofs) > /dev/null 2>&1 &
srv_pid=$!
set +m
srv_ok=0
for _ in $(seq 1 120); do
    if ! kill -0 "$srv_pid" 2>/dev/null; then break; fi
    if (exec 3<>/dev/tcp/127.0.0.1/$porta) 2>/dev/null; then srv_ok=1; break; fi
    sleep 1
done
if [ $srv_ok -ne 1 ]; then
    echo "FAIL servidor_falso nao subiu em 127.0.0.1:$porta"
    exit 1
fi

export HTTP_CLIENTE_PORTA=$porta
(cd "$here" && suite_padrao_tests "$here") || fail=1
exit $fail
