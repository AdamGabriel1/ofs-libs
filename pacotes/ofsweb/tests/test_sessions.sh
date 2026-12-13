#!/usr/bin/env bash
# Store de sessoes em disco (session_store): saida de tests/test_sessions.ofs comparada com
# tests/expected_sessions.txt, mais permissoes: pasta 0700 e arquivos de sessao 0600.
set -uo pipefail
cd "$(dirname "$0")/.."
OFS="${OFS:-ofs}"
dir="tests/.sessoes_teste"
rm -rf "$dir"
status=0

out=$(OFS_CRYSTALLIZE=0 NO_COLOR=1 OFS_PROGRESS=plain "$OFS" run tests/test_sessions.ofs 2>/dev/null)
if diff -u tests/expected_sessions.txt <(printf '%s\n' "$out"); then
  echo "PASS tests/test_sessions.ofs"
else
  echo "FAIL tests/test_sessions.ofs"; status=1
fi

modo_dir=$(stat -c %a "$dir" 2>/dev/null)
if [ "$modo_dir" = "700" ]; then echo "PASS sessoes: pasta 0700"; else echo "FAIL sessoes: pasta modo=$modo_dir"; status=1; fi
arquivos=0
for f in "$dir"/*; do
  [ -e "$f" ] || continue
  arquivos=$((arquivos + 1))
  modo=$(stat -c %a "$f")
  if [ "$modo" != "600" ]; then echo "FAIL sessoes: $f modo=$modo"; status=1; fi
done
if [ "$arquivos" -ge 1 ]; then echo "PASS sessoes: $arquivos arquivo(s) 0600"; else echo "FAIL sessoes: nenhum arquivo de sessao"; status=1; fi

rm -rf "$dir"
exit $status
