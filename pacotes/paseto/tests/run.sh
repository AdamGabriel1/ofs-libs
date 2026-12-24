#!/usr/bin/env bash
# Suite do paseto. Criterio e funcoes comuns em ../../../tests/suite_lib.sh. Roda tambem o exemplo do README.
set -u
export OFS_FFI_LIBS="${OFS_FFI_LIBS:-libcrypto.so.3}"
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1
exit $fail
