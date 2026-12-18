#!/usr/bin/env bash
# Suite do mqtt. Criterio por test_*.ofs (suite_padrao_tests): exit 0, nenhuma linha FAIL e pelo
# menos uma linha PASS. test_mqtt_pacote: codec puro (vetores da spec 3.1.1). test_mqtt_cliente:
# cliente contra servidor_mqtt.py (broker falso em Python, porta sorteada em 127.0.0.1).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0

tmp="$(mktemp -d)"
pid=""
cleanup() {
    [ -n "$pid" ] && kill "$pid" 2>/dev/null
    rm -rf "$tmp"
}
trap cleanup EXIT

porta_livre() {
    for _ in $(seq 1 50); do
        p=$(( 20000 + RANDOM % 30000 ))
        if ! (exec 3<>/dev/tcp/127.0.0.1/$p) 2>/dev/null; then echo "$p"; return; fi
    done
    echo ""
}

porta="$(porta_livre)"
fechada="$(porta_livre)"
python3 -I "$here/servidor_mqtt.py" "$porta" > /dev/null 2>&1 &
pid=$!
pronto=0
for _ in $(seq 1 60); do
    if (exec 3<>/dev/tcp/127.0.0.1/"$porta") 2>/dev/null; then pronto=1; break; fi
    sleep 0.5
done
if [ $pronto -ne 1 ]; then
    echo "FAIL servidor_mqtt nao subiu em 127.0.0.1:$porta"
    exit 1
fi

export MQTT_PORTA="$porta"
export MQTT_PORTA_FECHADA="$fechada"
(cd "$here" && suite_padrao_tests "$here") || fail=1
exit $fail
