#!/usr/bin/env bash
# Suite do pacote lumina: VM (sempre), paridade do lexer e do parser (com LUMINA_DIR).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
rc=0
bash "$here/run_vm.sh" || rc=1
bash "$here/paridade_lex.sh" "$@" || rc=1
bash "$here/paridade_parse.sh" "$@" || rc=1
exit $rc
