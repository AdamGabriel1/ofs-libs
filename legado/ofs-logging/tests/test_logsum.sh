#!/usr/bin/env bash
# Roda tools/logsum.ofs sobre uma entrada fixa e compara com a saida esperada.
set -u
if [ -f "$HOME/.local/bin/ofs.env" ]; then set -a; . "$HOME/.local/bin/ofs.env"; set +a; fi
here="$(cd "$(dirname "$0")" && pwd)"
root="$here/.."
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
printf '%s\n' \
  '2026-12-04T10:00:00 INFO iniciado porta=8080' \
  '2026-12-04T10:00:01 WARN "disco quase cheio" uso=91' \
  'lixo sem nivel' \
  '2026-12-04T10:00:02 ERROR falhou' > "$tmp"
"${OFS:-ofs}" run "$root/tools/logsum.ofs" < "$tmp" > "$tmp.out" 2>&1
if diff -u "$here/expected/logsum.txt" "$tmp.out"; then
  echo "PASS test_logsum"; rm -f "$tmp.out"
else
  echo "FAIL test_logsum"; rm -f "$tmp.out"; exit 1
fi
# nivel desconhecido: avisa no stderr e nao imprime linhas
"${OFS:-ofs}" run "$root/tools/logsum.ofs" FOO < "$tmp" > "$tmp.foo" 2> "$tmp.err"
if grep -q "nivel desconhecido 'FOO'" "$tmp.err" && ! grep -q "^20" "$tmp.foo"; then
  echo "PASS test_logsum_nivel_desconhecido"
else
  echo "FAIL test_logsum_nivel_desconhecido"; cat "$tmp.err"; exit 1
fi
rm -f "$tmp.foo" "$tmp.err"
