#!/usr/bin/env bash
# Suite do codificacao. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
suite_padrao_tests "$here"
rc=$?
# shortcut: SIGSEGV (139) aqui costuma ser do runtime do ofs (`ofs run`), nao do regex/; caso minimo em README.md.
[ $rc -ne 0 ] && echo "Aviso: se o FAIL acima for 'exit 139', e segfault do runtime do ofs; ver pacotes/regex/README.md (Bug conhecido)." >&2
exit $rc
