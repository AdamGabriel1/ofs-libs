#!/usr/bin/env bash
# Converte tests/exemplo.log em JSON Lines e compara linha a linha; conta niveis com logsum.
set -u
if [ -f "$HOME/.local/bin/ofs.env" ]; then set -a; . "$HOME/.local/bin/ofs.env"; set +a; fi
here="$(cd "$(dirname "$0")" && pwd)"
root="$here/.."
ofs_bin="${OFS:-ofs}"
tmp="$(mktemp)"
trap 'rm -f "$tmp" "$tmp.sum"' EXIT
fail=0
"$ofs_bin" run "$root/tools/logexport.ofs" < "$here/exemplo.log" > "$tmp" 2>&1
if diff -u "$here/expected/logexport.jsonl" "$tmp"; then echo "PASS test_logexport"; else echo "FAIL test_logexport"; fail=1; fi
"$ofs_bin" run "$root/tools/logsum.ofs" < "$here/exemplo.log" > "$tmp.sum" 2>&1
if diff -u "$here/expected/logsum_exemplo.txt" "$tmp.sum"; then echo "PASS test_logsum_exemplo"; else echo "FAIL test_logsum_exemplo"; fail=1; fi
exit $fail
