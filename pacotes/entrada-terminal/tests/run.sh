#!/usr/bin/env bash
# Suite do entrada-terminal. Os prompts sao alimentados por stdin: as respostas
# vao em um bloco por entrada. O teste de fim-de-entrada roda com /dev/null.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

# respostas em ordem: perguntar (texto), perguntar (vazio), confirmar s,
# confirmar n, confirmar vazio, confirmar vazio, selecionar 2, selecionar
# invalida 9, selecionar 1, selecionar vazio + invalida + valida
printf 'primeira resposta\n\n\ns\nn\n\n\n\n2\n9\n1\n3\n\n5\n2\n' | suite_run_test "$here/test_entrada_terminal.ofs" 1 "$here" || fail=1

# fim de entrada: stdin fechado de verdade
suite_run_test "$here/test_entrada_terminal_eof.ofs" 1 "$here" < /dev/null || fail=1
exit ${fail:-0}
