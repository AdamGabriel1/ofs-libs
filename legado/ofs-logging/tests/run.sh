#!/usr/bin/env bash
# Suite da fase 1: ofslog, ofsprop e logsum.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
root="$here/.."
fail=0
if [ -f "$HOME/.local/bin/ofs.env" ]; then set -a; . "$HOME/.local/bin/ofs.env"; set +a; fi
ofs_bin="${OFS:-ofs}"

# testes de propriedades: a ultima linha de report() termina com "0 falhas"
out="$("$ofs_bin" run "$here/test_ofslog.ofs" 2>&1)"
echo "$out"
if echo "$out" | grep -q "casos, 0 falhas" && echo "$out" | grep -q "^saida: 0$"; then
  echo "PASS test_ofslog"
else
  echo "FAIL test_ofslog"; fail=1
fi

bash "$here/test_logsum.sh" || fail=1
bash "$here/test_logexport.sh" || fail=1
exit $fail
