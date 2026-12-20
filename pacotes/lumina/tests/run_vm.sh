#!/usr/bin/env bash
# Regressao da maquina virtual lumavm: compara a saida de tests/vm_casos.ofs com tests/expected_vm.txt.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
out="$(env -i HOME="$HOME" PATH=/usr/bin:/bin TERM=dumb NO_COLOR=1 OFS_CRYSTALLIZE=0 OFS_PROGRESS=plain \
       /usr/bin/ofs run "$here/vm_casos.ofs" 2>&1)"
if diff <(echo "$out") "$here/expected_vm.txt" >/dev/null; then
    echo "PASS vm_casos ($(wc -l < "$here/expected_vm.txt") casos)"
else
    echo "FAIL vm_casos"; diff <(echo "$out") "$here/expected_vm.txt" | head -20; exit 1
fi
