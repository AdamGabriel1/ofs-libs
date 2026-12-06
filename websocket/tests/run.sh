#!/usr/bin/env bash
# Suite do websocket (etapa T03). Padrao de ofs-fase4/pcombinator/tests/run.sh.
#
# Criterio por arquivo tests/test_*.ofs: exit 0, nenhuma linha "FAIL" e pelo menos
# MIN[arquivo] linhas "PASS" (MIN = numero de checagens do arquivo; arquivo sem entrada falha).
#
# test_ws_loopback.ofs precisa do servidor de eco (tests/servidor_eco.ofs) em 127.0.0.1:19301.
# Antes de subi-lo, a porta tem de estar livre (senao FAIL: outro processo ocuparia a porta).
# Depois, a prontidao exige o PID vivo (kill -0) e conexao aceita na porta. Qualquer falha
# marca fail=1 e o teste de loopback e reportado como FAIL.
#
# Portas fixas em 127.0.0.1: 19101; 19201-19214; 19301; 19399; 19401-19406; 19501-19502.
# Se outro processo ocupar uma delas, o teste que a usa falha (listen retorna -1): sem fallback.
set -u
here="$(cd "$(dirname "$0")" && pwd)"

# Checagens esperadas por arquivo (contadas nos chk(...) de cada teste).
declare -A MIN=(
    [test_ws_b64_decode]=10
    [test_ws_base64]=6
    [test_ws_envio]=2
    [test_ws_frame]=26
    [test_ws_handshake]=2
    [test_ws_loopback]=7
    [test_ws_prazo]=11
    [test_ws_server]=16
    [test_ws_sha1]=8
)

srv_pid=""
cleanup() {
    if [ -n "$srv_pid" ]; then
        kill -- "-$srv_pid" 2>/dev/null
        wait "$srv_pid" 2>/dev/null
    fi
}
trap cleanup EXIT

fail=0
srv_ok=0
porta=19301
if [ -f "$here/test_ws_loopback.ofs" ]; then
    if (exec 3<>/dev/tcp/127.0.0.1/$porta) 2>/dev/null; then
        echo "FAIL porta $porta ja ocupada antes do servidor_eco (outro processo)"
        fail=1
    else
        set -m
        (cd "$here" && exec ofs run servidor_eco.ofs) > /dev/null 2>&1 &
        srv_pid=$!
        set +m
        for _ in $(seq 1 120); do
            if ! kill -0 "$srv_pid" 2>/dev/null; then break; fi
            if (exec 3<>/dev/tcp/127.0.0.1/$porta) 2>/dev/null; then srv_ok=1; break; fi
            sleep 1
        done
        if [ $srv_ok -ne 1 ] || ! kill -0 "$srv_pid" 2>/dev/null; then
            echo "FAIL servidor_eco nao subiu em 127.0.0.1:$porta (pid $srv_pid)"
            srv_ok=0
            fail=1
        fi
    fi
fi

for t in "$here"/test_*.ofs; do
    name="$(basename "$t" .ofs)"
    min="${MIN[$name]:-0}"
    if [ "$name" = "test_ws_loopback" ] && [ $srv_ok -ne 1 ]; then
        echo "FAIL $name (servidor_eco indisponivel)"
        fail=1
        continue
    fi
    out="$(cd "$here" && timeout 300 ofs run "$t" 2>&1)"
    code=$?
    echo "$out"
    npass="$(echo "$out" | grep -c '^PASS ')"
    nfail="$(echo "$out" | grep -c '^FAIL')"
    if [ $code -eq 0 ] && [ "$nfail" -eq 0 ] && [ "$min" -ge 1 ] && [ "$npass" -ge "$min" ]; then
        echo "PASS $name ($npass de no minimo $min checagens)"
    else
        echo "FAIL $name (exit $code, PASS $npass, FAIL $nfail, minimo $min)"
        fail=1
    fi
done
exit $fail
