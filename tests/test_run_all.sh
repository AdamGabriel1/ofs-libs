#!/usr/bin/env bash
# Testa que tests/run_all.sh sai != 0 quando uma suite estoura SUITE_TIMEOUT (imprime INTERROMPIDO).
# run_all.sh acha pacotes/ a partir da propria localizacao ($0/../..), entao o teste copia o script
# para um temporario com a mesma estrutura (tests/ e pacotes/) e roda la.
set -u

aqui="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d "${TMPDIR:-/tmp}/run_all_test.XXXXXX")"
trap 'rm -rf "$tmp"' EXIT

mkdir -p "$tmp/tests" "$tmp/pacotes/lenta/tests"
cp "$aqui/tests/run_all.sh" "$tmp/tests/run_all.sh"
# exec: o sleep substitui o bash da suite, assim o timeout o mata sem deixar orfao.
printf 'exec sleep 30\n' > "$tmp/pacotes/lenta/tests/run.sh"

# TMPDIR no temporario: logs e arquivo de resultado do run_all.sh tambem ficam la e somem no trap.
saida="$(TMPDIR="$tmp" SUITE_TIMEOUT=2 bash "$tmp/tests/run_all.sh" 2>&1)"
rc=$?

falhou=0
case "$saida" in
    *"INTERROMPIDO lenta"*) ;;
    *) echo "FAIL: saida sem 'INTERROMPIDO lenta'"; echo "$saida"; falhou=1 ;;
esac
if [ "$rc" -eq 0 ]; then
    echo "FAIL: run_all.sh saiu com 0 apesar do estouro de timeout"
    falhou=1
fi

if [ "$falhou" -eq 0 ]; then
    echo "PASS test_run_all"
fi
exit "$falhou"
