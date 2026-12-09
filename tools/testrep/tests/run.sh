#!/usr/bin/env bash
# Suite do testrep: roda o proprio testrep sobre fixtures (uma passa, uma falha de proposito).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
lib="$here/../lib/testrep.sh"
rel="$(mktemp)"
trap 'rm -f "$rel"' EXIT
fail=0
check() { echo "$2 $1"; [ "$2" = PASS ] || fail=1; }

out="$(bash "$lib" "$here/fixtures/passa")"; rc=$?
{ [ $rc -eq 0 ] && echo "$out" | grep -q '1 ok, 0 falha'; } && check "passa: exit 0 e resumo" PASS || check "passa: exit 0 e resumo" FAIL

out="$(bash "$lib" -o "$rel" "$here/fixtures/falha")"; rc=$?
{ [ $rc -eq 1 ] && echo "$out" | grep -q '^+<b>oi</b>' && echo "$out" | grep -q '0 ok, 1 falha'; } && check "falha: exit 1 com diff" PASS || check "falha: exit 1 com diff" FAIL
grep -q '&lt;b&gt;oi&lt;/b&gt;' "$rel" && ! grep -q '<b>oi</b>' "$rel" && check "html escapa conteudo" PASS || check "html escapa conteudo" FAIL

bash "$lib" "$here/nao_existe" >/dev/null 2>&1; [ $? -eq 2 ] && check "pasta inexistente: exit 2" PASS || check "pasta inexistente: exit 2" FAIL
exit $fail
