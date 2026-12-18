#!/usr/bin/env bash
# Roda a suite de cada pacote em pacotes/*/tests/run.sh, depois os testes de tools/ (pytest), e mostra um resumo.
# Sai com 1 se algum falhar. Usa o ofs do PATH.
#
# Variaveis: JOBS (padrao nproc), SUITE_TIMEOUT (segundos por suite, padrao 900; estouro vira INTERROMPIDO e sai != 0).
# Sinal (INT/TERM) ou morte do script: o resumo do que ja terminou e impresso e os filhos sao mortos.
#
# Paralelismo: as suites sem porta fixa rodam em paralelo (JOBS). As que abrem porta fixa em 127.0.0.1
# (SERIAL abaixo) rodam em sequencia entre si, em paralelo com o grupo sem porta.
# Evidencia da lista (grep em pacotes/*/tests): redis usa 19601 e 19650, websocket usa 19301, fixas.
# http-cliente e ofsweb sorteiam porta livre; o unico fixo do ofsweb e 8081 (test_site.sh), que nenhuma
# outra suite liga. Por isso so redis e websocket ficam em SERIAL.
set -u
inicio=$(date +%s)
root="$(cd "$(dirname "$0")/.." && pwd)"
logdir="${TMPDIR:-/tmp}"
jobs="${JOBS:-$(nproc 2>/dev/null || echo 2)}"
suite_timeout="${SUITE_TIMEOUT:-900}"

# Pacotes com porta fixa: nao podem rodar em paralelo entre si nem com as outras.
SERIAL="redis websocket"

roda_um() {
    local run="$1" pkg ini fim rc
    pkg="$(basename "$(dirname "$(dirname "$run")")")"
    ini=$(date +%s)
    if timeout "$suite_timeout" bash "$run" >"$logdir/ofs-suite-$pkg.log" 2>&1; then rc=0; else rc=$?; fi
    fim=$(date +%s)
    if [ "$rc" -eq 0 ]; then
        echo "PASS $pkg ($((fim - ini))s)"
    elif [ "$rc" -eq 124 ]; then
        echo "INTERROMPIDO $pkg (estouro de ${suite_timeout}s, log: $logdir/ofs-suite-$pkg.log)"
    else
        echo "FAIL $pkg ($((fim - ini))s, log: $logdir/ofs-suite-$pkg.log)"
    fi
    return "$rc"
}
export -f roda_um
export logdir suite_timeout

paralelas=(); seriais=()
for run in "$root"/pacotes/*/tests/run.sh; do
    pkg="$(basename "$(dirname "$(dirname "$run")")")"
    case " $SERIAL " in
        *" $pkg "*) seriais+=("$run") ;;
        *) paralelas+=("$run") ;;
    esac
done

resultado="$(mktemp)"
resumido=0
interrompido=0

# Imprime o resumo uma unica vez, com o que ja terminou (inclusive em morte do script).
# Depois do resumo, mostra o fim do log de cada falha, para nao precisar abrir arquivo.
resumo() {
    if [ "$resumido" -eq 0 ]; then
        resumido=1
        sort -k2 "$resultado" 2>/dev/null
        local ok falhas interr pkg log
        ok=$(grep -c '^PASS ' "$resultado" 2>/dev/null || true)
        falhas=$(grep -c '^FAIL ' "$resultado" 2>/dev/null || true)
        interr=$(grep -c '^INTERROMPIDO ' "$resultado" 2>/dev/null || true)
        echo "Total: $ok ok, $falhas falha(s), $interr interrompida(s), em $(( $(date +%s) - inicio ))s"
        awk '/^(FAIL|INTERROMPIDO) /{print $2}' "$resultado" 2>/dev/null | while read -r pkg; do
            log="$logdir/ofs-suite-$pkg.log"
            [ -f "$log" ] || continue
            echo "--- fim do log de $pkg ($log)"
            tail -n 15 "$log"
        done
    fi
}

# Interrompido: mata o grupo de processos (inclui suites e ofs), sem se matar antes de imprimir.
interrompe() {
    trap '' INT TERM
    interrompido=1
    resumo
    echo "INTERROMPIDO: suites em andamento foram encerradas (saida 130)" >&2
    kill -TERM 0 2>/dev/null
    wait 2>/dev/null
    rm -f "$resultado"
    exit 130
}

fim() {
    local rc=$?
    trap - EXIT
    # Interrupcao nunca sai com 0, mesmo que $? nao chegue como 130 no EXIT.
    if [ "$interrompido" -eq 1 ]; then rc=130; fi
    resumo
    rm -f "$resultado"
    exit "$rc"
}
trap fim EXIT
trap interrompe INT TERM

# Grupo com porta: sequencial entre si, mas em paralelo com o grupo sem porta.
(
    for run in "${seriais[@]}"; do
        roda_um "$run" >>"$resultado" 2>&1 || true
    done
) &
serial_pid=$!

# Grupo sem porta: em paralelo
printf '%s\n' "${paralelas[@]}" | xargs -P "$jobs" -I{} bash -c 'roda_um "$1"' _ {} >>"$resultado" 2>&1 || true

wait "$serial_pid"

# Testes de tools/ (pytest): sem rede, sem porta. Entram no mesmo resumo e no mesmo codigo de saida.
if (cd "$root" && timeout "$suite_timeout" python3 -B -m pytest -p no:cacheprovider -q tools) \
    >"$logdir/ofs-suite-tools.log" 2>&1; then
    echo "PASS tools (pytest)" >>"$resultado"
else
    echo "FAIL tools (pytest, log: $logdir/ofs-suite-tools.log)" >>"$resultado"
fi

# Saida ordenada por pacote, e codigo de saida: 1 se alguma suite falhou.
resumo
if grep -Eq '^(FAIL|INTERROMPIDO) ' "$resultado"; then rc=1; else rc=0; fi
exit "$rc"
