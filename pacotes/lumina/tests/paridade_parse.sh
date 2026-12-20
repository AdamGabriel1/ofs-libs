#!/usr/bin/env bash
# Paridade entre o parser OFS (lib/lumina_parse.ofs) e o parser Python do Lumina.
# Uso: LUMINA_DIR=/caminho/Lumina bash tests/paridade_parse.sh   (ou bash tests/paridade_parse.sh /caminho/Lumina)
# Sem Lumina, sai com 0 e avisa: a paridade so roda com a referencia presente.
# Para cada tests/casos_parser/*.lm compara a arvore (uma linha por instrucao) na S-expressao.
# Mensagens de ERRO podem diferir; compara-se so a linha, a coluna e a tag ERRO.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
lum="${1:-${LUMINA_DIR:-}}"
if [ -z "$lum" ] || [ ! -d "$lum" ]; then
    echo "SKIP paridade_parse: defina LUMINA_DIR com a pasta do Lumina para rodar"; exit 0
fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
fail=0; ok=0
norm() { awk -F'\t' 'BEGIN{OFS="\t"} $1=="ERRO"{$2="*"} {print}' "$1"; }
for f in "$here"/casos_parser/*.lm; do
    nome="$(basename "$f")"
    python3 -I "$here/dump_ast.py" "$lum" "$f" > "$tmp/py.txt" 2>"$tmp/pyerr.txt" || {
        echo "FAIL $nome (python falhou: $(head -c 200 "$tmp/pyerr.txt"))"; fail=$((fail+1)); continue; }
    if ! env -i HOME="$HOME" PATH=/usr/bin:/bin TERM=dumb NO_COLOR=1 OFS_CRYSTALLIZE=0 OFS_PROGRESS=plain \
         LEX_FILE="$f" timeout 300 /usr/bin/ofs run "$here/../tools/ast_dump.ofs" > "$tmp/ofs.txt" 2>"$tmp/err.txt"; then
        echo "FAIL $nome (ofs falhou: $(head -c 200 "$tmp/err.txt"))"; fail=$((fail+1)); continue
    fi
    if diff -q <(norm "$tmp/py.txt") <(norm "$tmp/ofs.txt") >/dev/null; then
        echo "PASS $nome ($(wc -l < "$tmp/py.txt") instrucoes)"; ok=$((ok+1))
    else
        echo "FAIL $nome (primeira diferenca:)"; diff <(norm "$tmp/py.txt") <(norm "$tmp/ofs.txt") | head -6; fail=$((fail+1))
    fi
done
echo "resumo parser: $ok iguais, $fail diferentes"
[ $fail -eq 0 ]
