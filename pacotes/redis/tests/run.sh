#!/usr/bin/env bash
# Suite do cliente redis (etapa T03). Padrao de ofs-fase4/websocket/tests/run.sh.
#
# Criterio por arquivo tests/test_*.ofs: exit 0, nenhuma linha "FAIL" e pelo menos
# MIN[arquivo] linhas "PASS" (MIN = numero de checagens do arquivo; arquivo sem entrada falha).
#
# Todos os testes conectam no servidor falso (tests/servidor_falso.ofs) em 127.0.0.1:19601.
# Antes de subi-lo, a porta tem de estar livre (senao FAIL: outro processo ocuparia a porta).
# Depois, a prontidao exige o PID vivo (kill -0) e conexao aceita na porta, com espera de ate 120 s.
# Redis nao esta instalado nesta maquina: o servidor falso substitui o Redis real.
#
# Portas fixas em 127.0.0.1: 19601 (servidor falso) e 19650 (sem servidor, teste de recusa).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

# Checagens esperadas por arquivo (contadas nos chk(...) de cada teste).
declare -A MIN=(
    [test_redis_parser]=15
    [test_redis_comandos]=8
    [test_redis_limites]=9
    [test_redis_api]=10
    [test_redis_prazo]=4
    [test_redis_loopback]=5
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
porta=19601
if (exec 3<>/dev/tcp/127.0.0.1/$porta) 2>/dev/null; then
    quem="$(ss -ltnp 2>/dev/null | grep "127.0.0.1:$porta " | sed -n 's/.*users:((\(.*\))).*/\1/p')"
    echo "FAIL porta $porta ja ocupada antes do servidor_falso (processo: ${quem:-desconhecido}). Encerre-o e rode de novo."
    fail=1
else
    set -m
    (cd "$here" && exec ofs run servidor_falso.ofs) > /dev/null 2>&1 &
    srv_pid=$!
    set +m
    for _ in $(seq 1 120); do
        if ! kill -0 "$srv_pid" 2>/dev/null; then break; fi
        if (exec 3<>/dev/tcp/127.0.0.1/$porta) 2>/dev/null; then srv_ok=1; break; fi
        sleep 1
    done
    if [ $srv_ok -ne 1 ] || ! kill -0 "$srv_pid" 2>/dev/null; then
        echo "FAIL servidor_falso nao subiu em 127.0.0.1:$porta (pid $srv_pid)"
        srv_ok=0
        fail=1
    fi
fi

for t in "$here"/test_*.ofs; do
    name="$(basename "$t" .ofs)"
    min="${MIN[$name]:-0}"
    if [ $srv_ok -ne 1 ]; then
        echo "FAIL $name (servidor_falso indisponivel)"
        fail=1
        continue
    fi
    suite_run_test "$t" "$min" "$here" || fail=1
done
exit $fail
