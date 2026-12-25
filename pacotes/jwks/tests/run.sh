#!/usr/bin/env bash
# Suite do jwks. tests/gera.py cria chaves e tokens com o openssl do sistema. Nao usa a internet.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_LINK_LIBS="${OFS_LINK_LIBS:--lssl -lcrypto}"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libssl.so.3:libcrypto.so.3}"
JWKS_DIR="$(mktemp -d)"
export JWKS_DIR
trap 'rm -rf "$JWKS_DIR"' EXIT
python3 "$here/gera.py" "$JWKS_DIR" || { echo "FAIL gera.py"; exit 1; }
fail=0
suite_padrao_tests "$here" || fail=1
if ofs check "$here/../exemplos/uso.ofs" >"$JWKS_DIR/check" 2>&1; then echo "PASS exemplo compila"; else cat "$JWKS_DIR/check"; echo "FAIL exemplo nao compila"; fail=1; fi
exit $fail
