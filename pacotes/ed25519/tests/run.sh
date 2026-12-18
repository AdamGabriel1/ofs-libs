#!/usr/bin/env bash
# Suite do ed25519. Criterio por test_*.ofs (suite_padrao_tests): exit 0, nenhuma linha
# FAIL e pelo menos uma linha PASS. Sem internet: vetores do RFC 8032 na literal.
# EVP do OpenSSL em runtime (OFS_FFI_LIBS), como o https-cliente.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libcrypto.so.3}"
fail=0

(cd "$here" && suite_padrao_tests "$here") || fail=1
exit $fail
