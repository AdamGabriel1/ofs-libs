#!/usr/bin/env bash
# Suite do scrypt. Confere contra a RFC 7914 e contra um texto gerado pelo Python.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_LINK_LIBS="${OFS_LINK_LIBS:--lcrypto}"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libcrypto.so.3}"
SCRYPT_PY="$(python3 -c '
import base64, hashlib
b = lambda x: base64.b64encode(x).decode().rstrip("=")
sal = bytes(range(0, 256, 17))
print(f"$scrypt$ln=12,r=8,p=2${b(sal)}${b(hashlib.scrypt(b"segredo", salt=sal, n=4096, r=8, p=2, dklen=32))}")')" || { echo "FAIL python3 com hashlib.scrypt"; exit 1; }
export SCRYPT_PY
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1
exit $fail
