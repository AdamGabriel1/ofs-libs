#!/usr/bin/env bash
# Suite do sqlcli. Para cada test_*.ofs, roda `ofs run` e compara a saida com o .expected ao lado.
# Diferenca ou erro de execucao faz falhar (exit 1) com a diferenca impressa. `ofs test` nao compara saida, por isso nao e usado aqui.
# OFS_CRYSTALLIZE=0: mesmo cuidado do suite_lib.sh (cache de bibliotecas compiladas do ofs).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
export OFS_CRYSTALLIZE=0 NO_COLOR=1
fail=0
for t in "$here"/test_*.ofs; do
    nome="$(basename "$t" .ofs)"
    esperado="$here/$nome.expected"
    saida="$(mktemp)"
    if ! (cd "$here" && timeout 600 ofs run "$t" < /dev/null > "$saida" 2>&1); then
        echo "FALHA $nome: ofs run terminou com erro"
        cat "$saida"
        fail=1
    elif ! diff -u "$esperado" "$saida" > "$saida.diff"; then
        echo "FALHA $nome: saida diferente de $(basename "$esperado")"
        cat "$saida.diff"
        fail=1
    else
        echo "PASS $nome"
    fi
    rm -f "$saida" "$saida.diff"
done
exit $fail
