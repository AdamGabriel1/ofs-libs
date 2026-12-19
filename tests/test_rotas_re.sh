#!/usr/bin/env bash
# get_re (rota por regex), padrao invalido recusado e static_max_bytes configuravel (socket real).
set -uo pipefail
trap '' PIPE
cd "$(dirname "$0")/.."
OFS="${OFS:-ofs}"
port=$((20000 + RANDOM % 20000))
status=0
work=$(mktemp -d)
mkdir -p "$work/pub"
printf '0123456789ABCDEF' > "$work/pub/grande.css"
printf 'ok' > "$work/pub/pequeno.css"
server="tests/.rotas_re_server.$$.ofs"
cat > "$server" <<OFS_EOF
attach {F:../lib/ofsweb.ofs}
vein numero(req: Request) -> Response { return ofsweb.text(200, "numero " + req.path); }
core main() {
    forge app = ofsweb.app();
    ofsweb.static_dir(app, "$work/pub/");
    ofsweb.static_max_bytes(app, 10);
    ofsweb.get_re(app, "/post/[0-9]+", numero);
    ofsweb.get_re(app, "/quebrado(", numero);
    forge r = ofsweb.serve(app, $port);
    if (r != 0) { exit(r); }
}
OFS_EOF
OFS_CRYSTALLIZE=0 NO_COLOR=1 OFS_PROGRESS=plain "$OFS" run "$server" > "$work/out.txt" 2> "$work/err.txt" &
for _ in $(seq 1 60); do (exec 3<>/dev/tcp/127.0.0.1/$port) 2>/dev/null && break; sleep 0.25; done

req() { # $1 = caminho; devolve a linha de status
  exec 3<>/dev/tcp/127.0.0.1/$port
  printf 'GET %s HTTP/1.1\r\nHost: t\r\nConnection: close\r\n\r\n' "$1" >&3
  timeout 5 cat <&3 2>/dev/null | tr -d '\r' | head -n 1
  exec 3<&-
}
expect() { # $1 = descricao, $2 = caminho, $3 = status esperado
  local got; got=$(req "$2")
  if [[ "$got" == "HTTP/1.1 $3"* ]]; then echo "PASS $1"; else echo "FAIL $1 (esperado $3, veio: $got)"; status=1; fi
}
expect "regex casa /post/12 -> 200" /post/12 200
expect "regex nao casa /post/ab -> 404" /post/ab 404
expect "regex casa o caminho inteiro (sem prefixo) -> 404" /x/post/12 404
expect "estatico acima de static_max_bytes -> 404" /grande.css 404
expect "estatico dentro do teto -> 200" /pequeno.css 200

if grep -q 'padrao de rota invalido' "$work/err.txt"; then echo "PASS padrao invalido recusado com mensagem"; else echo "FAIL padrao invalido sem mensagem"; status=1; fi

kill "$!" 2>/dev/null
for owner in $(ss -ltnp 2>/dev/null | grep ":$port " | grep -o 'pid=[0-9]*' | cut -d= -f2); do kill "$owner" 2>/dev/null; done
rm -rf "$work" "$server"
exit $status
