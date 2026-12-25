#!/usr/bin/env bash
# Suite do llm-cliente. Sobe tests/servidor.py em 127.0.0.1, com e sem TLS, e certificado temporario. Nao usa a internet nem modelo de verdade.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_LINK_LIBS="${OFS_LINK_LIBS:--lssl -lcrypto}"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libssl.so.3:libcrypto.so.3}"
tmp="$(mktemp -d)"
srv=""
trap '[ -n "$srv" ] && kill "$srv" 2>/dev/null; rm -rf "$tmp"' EXIT
openssl req -x509 -newkey rsa:2048 -nodes -keyout "$tmp/chave.pem" -out "$tmp/cert.pem" -days 1 \
    -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost" >/dev/null 2>&1 || { echo "FAIL openssl req"; exit 1; }
python3 -I "$here/servidor.py" "$tmp/cert.pem" "$tmp/chave.pem" > "$tmp/portas" &
srv=$!
for _ in $(seq 100); do [ -s "$tmp/portas" ] && break; sleep 0.1; done
read -r LLM_TLS LLM_PLANA < "$tmp/portas" || { echo "FAIL servidor.py nao subiu"; exit 1; }
export LLM_TLS LLM_PLANA LLM_CA="$tmp/cert.pem"
fail=0
suite_padrao_tests "$here" || fail=1
if ofs check "$here/../exemplos/uso.ofs" >"$tmp/check" 2>&1; then echo "PASS exemplo compila"; else cat "$tmp/check"; echo "FAIL exemplo nao compila"; fail=1; fi
exit $fail
