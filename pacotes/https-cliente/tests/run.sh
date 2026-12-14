#!/usr/bin/env bash
# Suite do https_cliente. Criterio por test_*.ofs (suite_padrao_tests): exit 0, nenhuma linha FAIL
# e pelo menos uma linha PASS. Sem internet: validacao de URL, conexao recusada em 127.0.0.1:1 e
# TLS contra servidor local (servidor_tls.py, cert autoassinado novo em diretorio temporario).
# Liga com OpenSSL do sistema (OFS_LINK_LIBS), como em ofs-ai-kit/docs/GETTING_STARTED.md.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_LINK_LIBS="${OFS_LINK_LIBS:--lssl -lcrypto}"
# ofs run (interpretador) resolve externs por OFS_FFI_LIBS, nao por OFS_LINK_LIBS
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libssl.so.3:libcrypto.so.3}"

tmp="$(mktemp -d)"
srv_pid=""
trap '[ -n "$srv_pid" ] && kill "$srv_pid" 2>/dev/null; rm -rf "$tmp"' EXIT

openssl req -x509 -newkey rsa:2048 -nodes -keyout "$tmp/chave.pem" -out "$tmp/cert.pem" -days 1 \
    -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" >/dev/null 2>&1 \
    || { echo "FAIL tls_servidor (openssl req)"; exit 1; }
python3 -I "$here/servidor_tls.py" "$tmp/cert.pem" "$tmp/chave.pem" > "$tmp/porta" &
srv_pid=$!
for _ in $(seq 50); do [ -s "$tmp/porta" ] && break; sleep 0.1; done
if [ ! -s "$tmp/porta" ]; then echo "FAIL tls_servidor (sem porta)"; exit 1; fi
export HTTPS_TESTE_PORTA="$(cat "$tmp/porta")"
export HTTPS_TESTE_CA="$tmp/cert.pem"

suite_padrao_tests "$here"
