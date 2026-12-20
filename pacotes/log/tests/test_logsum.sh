#!/usr/bin/env bash
# Testa tools/logsum.ofs sobre entrada no formato do pacote log (modo texto).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
root="$here/.."
ofs_bin="${OFS:-ofs}"
tmp="$(mktemp)"; trap 'rm -f "$tmp" "$tmp.out" "$tmp.err"' EXIT
printf '%s\n' \
  '1733313600 info iniciado porta=8080' \
  '1733313601 warn disco uso=91' \
  'lixo sem nivel' \
  '1733313602 erro falhou' > "$tmp"
fail=0
"$ofs_bin" run "$root/tools/logsum.ofs" < "$tmp" > "$tmp.out" 2>&1
if diff -u "$here/expected/logsum.txt" "$tmp.out" >/dev/null; then echo "PASS test_logsum"; else echo "FAIL test_logsum"; fail=1; fi
"$ofs_bin" run "$root/tools/logsum.ofs" FOO < "$tmp" > "$tmp.out" 2> "$tmp.err"
if grep -q "nivel desconhecido 'FOO'" "$tmp.err" && ! grep -q "^1733" "$tmp.out"; then
  echo "PASS test_logsum_nivel_desconhecido"; else echo "FAIL test_logsum_nivel_desconhecido"; fail=1; fi
exit $fail
