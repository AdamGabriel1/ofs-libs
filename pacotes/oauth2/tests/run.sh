#!/usr/bin/env bash
# Suite do oauth2. Sobe tests/servidor.py com TLS em 127.0.0.1, porta livre e certificado temporario. Nao usa a internet.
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
python3 -I "$here/servidor.py" "$tmp/cert.pem" "$tmp/chave.pem" > "$tmp/porta" &
srv=$!
for _ in $(seq 100); do [ -s "$tmp/porta" ] && break; sleep 0.1; done
[ -s "$tmp/porta" ] || { echo "FAIL servidor.py nao subiu"; exit 1; }
export O2_PORTA="$(cat "$tmp/porta")" O2_CA="$tmp/cert.pem"
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1
exit $fail
