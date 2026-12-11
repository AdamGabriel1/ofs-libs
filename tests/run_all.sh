#!/usr/bin/env bash
# Roda a suite de cada pacote em pacotes/*/tests/run.sh e mostra um resumo. Sai com 1 se algum falhar.
# Usa o ofs do PATH.
#
# Paralelismo: as suites sem porta de rede rodam em paralelo (JOBS, padrao = nproc).
# As que abrem porta fixa em 127.0.0.1 (SERIAL abaixo) rodam em sequencia, depois, para nao colidir.
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
logdir="${TMPDIR:-/tmp}"
jobs="${JOBS:-$(nproc 2>/dev/null || echo 2)}"

# Pacotes com porta fixa: nao podem rodar em paralelo entre si nem com as outras.
SERIAL="http-cliente ofsweb redis websocket"

roda_um() {
    local run="$1" pkg ini fim rc
    pkg="$(basename "$(dirname "$(dirname "$run")")")"
    ini=$(date +%s)
    if bash "$run" >"$logdir/ofs-suite-$pkg.log" 2>&1; then rc=0; else rc=1; fi
    fim=$(date +%s)
    if [ "$rc" -eq 0 ]; then
        echo "PASS $pkg ($((fim - ini))s)"
    else
        echo "FAIL $pkg ($((fim - ini))s, log: $logdir/ofs-suite-$pkg.log)"
    fi
    return "$rc"
}
export -f roda_um
export logdir

paralelas=(); seriais=()
for run in "$root"/pacotes/*/tests/run.sh; do
    pkg="$(basename "$(dirname "$(dirname "$run")")")"
    case " $SERIAL " in
        *" $pkg "*) seriais+=("$run") ;;
        *) paralelas+=("$run") ;;
    esac
done

resultado="$(mktemp)"
trap 'rm -f "$resultado"' EXIT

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

# Saida ordenada por pacote, e codigo de saida: 1 se alguma suite falhou.
sort -k2 "$resultado"
if grep -q '^FAIL ' "$resultado"; then exit 1; fi
exit 0
