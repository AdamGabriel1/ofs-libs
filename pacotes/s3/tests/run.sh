#!/usr/bin/env bash
# Suite do s3. Sobe tests/servidor.py em 127.0.0.1, numa porta livre. Nao usa a internet nem uma conta de verdade.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_LINK_LIBS="${OFS_LINK_LIBS:--lssl -lcrypto}"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libssl.so.3:libcrypto.so.3}"
tmp="$(mktemp -d)"
python3 -I "$here/servidor.py" > "$tmp/porta" &
srv=$!
trap 'kill "$srv" 2>/dev/null; rm -rf "$tmp"' EXIT
for _ in $(seq 100); do [ -s "$tmp/porta" ] && break; sleep 0.1; done
[ -s "$tmp/porta" ] || { echo "FAIL servidor.py nao subiu"; exit 1; }
export S3_PORTA="$(cat "$tmp/porta")"
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1
exit $fail
