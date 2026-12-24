#!/usr/bin/env bash
# Suite do jsonrpc: testes de texto, o exemplo do README e o servidor por entrada e saida padrao nos dois formatos.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"
fail=0
suite_padrao_tests "$here" || fail=1
suite_exemplo "$here/../exemplos/uso.ofs" || fail=1

# confere NOME ESPERADO CODIGO LSP: entrada pelo stdin
confere() {
    local out code
    out="$(cd "$here" && RPC_LSP="$4" timeout 600 ofs run servidor_stdio.ofs; echo "saida $?")"
    code="${out##*saida }"
    out="${out%saida *}"
    if [ "$out" = "$2" ] && [ "$code" -eq "$3" ]; then echo "PASS $1"; else echo "FAIL $1 (codigo $code): $out"; fail=1; fi
}
p1='{"jsonrpc":"2.0","method":"eco","params":["é"],"id":1}'
p2='{"jsonrpc":"2.0","method":"eco","id":2}'
n='{"jsonrpc":"2.0","method":"eco"}'
r1='{"jsonrpc":"2.0","id":1,"result":["é"]}'
r2='{"jsonrpc":"2.0","id":2,"result":null}'
quadro() { printf 'Content-Length: %d\r\n\r\n%s' "$(printf %s "$1" | wc -c)" "$1"; }

confere "stdio por linhas" "$r1"$'\n'"$r2"$'\n' 0 0 < <(printf '%s\r\n\n%s\n%s' "$p1" "$n" "$p2")
confere "stdio com linha grande demais" "" 3 0 < <(printf '%0300d\n' 0)
confere "stdio lsp" "$(quadro "$r1")$(quadro "$r2")" 0 1 < <(printf 'Content-Type: x\r\n'; quadro "$p1"; quadro "$n"; quadro "$p2")
confere "stdio lsp sem Content-Length" "" 3 1 < <(printf 'X: 1\r\n\r\n{}')
confere "stdio lsp cortado" "" 3 1 < <(printf 'Content-Length: 50\r\n\r\n{}')
exit $fail
