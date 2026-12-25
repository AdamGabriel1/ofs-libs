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
# mensagem com '=' e espaco (saida do ofslog) e controles JSON (tab, 0x01)
printf '%s\n' '2026-12-04T10:00:05 WARN "conexao x=1 falhou" porta=80' $'2026-12-04T10:00:06 INFO "a\tb\x01c"' > "$tmp.ctl"
printf '%s\n' '{"nivel":"WARN","mensagem":"conexao x=1 falhou","ts":"2026-12-04T10:00:05","porta":"80"}' \
  '{"nivel":"INFO","mensagem":"a\tb\u0001c","ts":"2026-12-04T10:00:06"}' > "$tmp.ctl.exp"
"$ofs_bin" run "$root/tools/logexport.ofs" < "$tmp.ctl" > "$tmp.ctl.out" 2>&1
if diff -u "$tmp.ctl.exp" "$tmp.ctl.out"; then echo "PASS test_logexport_quoting"; else echo "FAIL test_logexport_quoting"; fail=1; fi
rm -f "$tmp.ctl" "$tmp.ctl.exp" "$tmp.ctl.out"
exit $fail
