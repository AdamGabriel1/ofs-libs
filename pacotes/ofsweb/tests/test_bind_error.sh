#!/usr/bin/env bash
# serve com porta ocupada: a mensagem diz o motivo (EADDRINUSE) e serve devolve 2.
set -uo pipefail
trap '' PIPE
cd "$(dirname "$0")/.."
OFS="${OFS:-ofs}"
port=$((20000 + RANDOM % 20000))
status=0
# ocupa a porta com um servidor simples
python3 -m http.server "$port" --bind 127.0.0.1 >/dev/null 2>&1 &
holder=$!
sleep 1
server="tests/.bind_server.$$.ofs"
cat > "$server" <<OFS_EOF
attach {F:../lib/ofsweb.ofs}
core main() {
    forge app = ofsweb.app();
    forge r = ofsweb.serve(app, $port);
    if (r == 2) { echo("retorno=2"); }
}
OFS_EOF
out=$(OFS_CRYSTALLIZE=0 NO_COLOR=1 OFS_PROGRESS=plain "$OFS" run "$server" 2>&1)
if grep -q 'porta ja esta em uso' <<<"$out" && grep -q 'retorno=2' <<<"$out"; then
  echo "PASS test_bind_error (porta ocupada: motivo e retorno 2)"
else
  echo "FAIL test_bind_error"; echo "$out"; status=1
fi
rm -f "$server"
kill "$holder" 2>/dev/null
for owner in $(ss -ltnp 2>/dev/null | grep ":$port " | grep -o 'pid=[0-9]*' | cut -d= -f2); do kill "$owner" 2>/dev/null; done
exit $status
