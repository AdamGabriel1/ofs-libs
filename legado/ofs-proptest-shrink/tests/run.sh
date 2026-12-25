#!/usr/bin/env bash
# Suite do ofsprop com shrinking: texto, JSON e codigo de saida do ofs.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$HOME/.local/bin/ofs.env" ]; then set -a; . "$HOME/.local/bin/ofs.env"; set +a; fi
ofs_bin="${OFS:-ofs}"
fail=0

raw="$(cd "$here" && "$ofs_bin" run test_shrink.ofs 2>&1)"
code=$?
out="$(printf '%s\n' "$raw" | sed 's/\x1b\[[0-9;]*m//g')"
echo "$out"

[ $code -eq 0 ] || { echo "FAIL: ofs saiu com codigo $code"; fail=1; }
echo "$out" | grep -q "ERRO" && { echo "FAIL: erro de compilacao"; fail=1; }

# contraexemplos minimos
echo "$out" | grep -q 'contraexemplo minimo de "x < 10": 10$' || { echo "FAIL: x<10 nao reduziu a 10"; fail=1; }
echo "$out" | grep -q 'contraexemplo minimo de "soma < 100": \[30,70\]$' || { echo "FAIL: lista nao reduziu a [30,70]"; fail=1; }

# propriedades de shrinking passam (a falha de API e JSON sao intencionais)
echo "$out" | grep -q "ofsprop-shrink: .* casos, 0 falhas" || { echo "FAIL: falhas nas propriedades de shrinking"; fail=1; }

# saida JSON: cada linha que comeca com { tem que ser JSON valido
json_lines="$(echo "$out" | grep '^{' || true)"
[ -n "$json_lines" ] || { echo "FAIL: sem saida JSON"; fail=1; }
if [ -n "$json_lines" ]; then
  printf '%s\n' "$json_lines" | python3 -c 'import json,sys; [json.loads(l) for l in sys.stdin]' \
    && echo "json: $(printf '%s\n' "$json_lines" | wc -l) linhas validas" \
    || { echo "FAIL: JSON invalido"; fail=1; }
fi

if [ $fail -eq 0 ]; then echo "PASS test_shrink"; else echo "FAIL test_shrink"; fi
exit $fail
