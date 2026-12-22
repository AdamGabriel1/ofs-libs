#!/usr/bin/env bash
# Funcoes comuns aos run.sh da fase 4 (regex, websocket, compressao, redis).
# Uso, a partir do run.sh de cada projeto:
#     source "$(cd "$(dirname "$0")/../../.." && pwd)/tests/suite_lib.sh"   # run.sh em pacotes/<nome>/tests/
#
# Criterio de FAIL por arquivo de teste (suite_run_test); PASS exige o contrario de todos:
#   - exit code de `timeout 600 ofs run` diferente de 0 (inclui estouro do tempo, exit 124);
#   - alguma linha da saida que comece com "FAIL" (sem espaco: "FAIL" solto tambem conta);
#   - menos de MIN linhas que comecem com "PASS " (com espaco) na saida.
# Sem MIN explicito, o minimo e 1. Arquivo com MIN=0 nao e aceito: MIN precisa ser >= 1.
# Saida do ofs vai para stdout (com o resumo PASS/FAIL no fim), e o run.sh da suite decide o codigo final.
#
# O ofs usado e o do PATH (em /usr/bin). Nao ha carregamento de ofs.env nem de ~/.local/bin.
# OFSCC_MAX_CPU_SECONDS: /usr/bin/ofs limita o CPU a 60 s; o padrao aqui e 900.

export OFSCC_MAX_CPU_SECONDS="${OFSCC_MAX_CPU_SECONDS:-900}"
# OFS_CRYSTALLIZE=0: desliga o cache de bibliotecas compiladas (~/.cache/ofs/quartz). Com o cache ligado,
# `ofs run` do regex segfaulta em re_casa_op (ver pacotes/regex/README.md, "Bug conhecido do runtime do ofs").
export OFS_CRYSTALLIZE="${OFS_CRYSTALLIZE:-0}"

# suite_run_test ARQUIVO [MIN] [DIR]
# Roda `ofs run ARQUIVO` (dentro de DIR, se dado), imprime a saida e uma linha PASS/FAIL.
# Retorna 0 se o arquivo passou, 1 caso contrario.
suite_run_test() {
    local arquivo="$1" min="${2:-1}" dir="${3:-}"
    local name out code npass nfail
    name="$(basename "$arquivo" .ofs)"
    if [ -n "$dir" ]; then
        out="$(cd "$dir" && timeout 600 ofs run "$arquivo" 2>&1)"
    else
        out="$(timeout 600 ofs run "$arquivo" 2>&1)"
    fi
    code=$?
    echo "$out"
    npass="$(echo "$out" | grep -c '^PASS ')"
    nfail="$(echo "$out" | grep -c '^FAIL')"
    if [ $code -eq 0 ] && [ "$nfail" -eq 0 ] && [ "$min" -ge 1 ] && [ "$npass" -ge "$min" ]; then
        echo "PASS $name ($npass de no minimo $min checagens)"
        return 0
    fi
    echo "FAIL $name (exit $code, PASS $npass, FAIL $nfail, minimo $min)"
    return 1
}

# suite_padrao_tests DIR
# Roda cada test_*.ofs de DIR em ordem alfabetica, sem MIN explicito. Retorna 1 se algum falhar.
suite_padrao_tests() {
    local dir="$1" t fail=0
    for t in "$dir"/test_*.ofs; do
        suite_run_test "$t" 1 || fail=1
    done
    return $fail
}

# suite_exemplo ARQUIVO
# Roda um exemplo da documentacao: exige exit 0 e alguma saida. Retorna 1 se falhar.
suite_exemplo() {
    local arquivo="$1" out code
    out="$(cd "$(dirname "$arquivo")" && timeout 600 ofs run "$arquivo" 2>&1)"
    code=$?
    if [ $code -eq 0 ] && [ -n "$out" ]; then
        echo "PASS exemplo $(basename "$arquivo" .ofs)"
        return 0
    fi
    echo "$out"
    echo "FAIL exemplo $(basename "$arquivo" .ofs) (exit $code)"
    return 1
}
