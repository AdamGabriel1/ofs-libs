#!/usr/bin/env bash
# Roda cada *.ofs de uma pasta com `ofs run` e compara a saida com o .expected ao lado.
# Uso: testrep.sh [-o relatorio.html] pasta
# Exit: 0 tudo ok; 1 alguma falha; 2 uso incorreto ou ofs ausente.
set -u

saida_html=""
while getopts "o:" opt; do
    case "$opt" in
        o) saida_html="$OPTARG" ;;
        *) echo "uso: testrep.sh [-o relatorio.html] pasta" >&2; exit 2 ;;
    esac
done
shift $((OPTIND - 1))
[ $# -eq 1 ] || { echo "uso: testrep.sh [-o relatorio.html] pasta" >&2; exit 2; }
pasta="$(cd "$1" 2>/dev/null && pwd)" || { echo "pasta nao encontrada: $1" >&2; exit 2; }
command -v ofs >/dev/null || { echo "ofs nao encontrado no PATH" >&2; exit 2; }

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export OFS_SEMI=warn OFS_CRYSTALLIZE=0 NO_COLOR=1

# Escapa HTML: & primeiro, depois < > ".
esc() { sed -e 's/&/\&amp;/g' -e 's/</\&lt;/g' -e 's/>/\&gt;/g' -e 's/"/\&quot;/g'; }

total=0; ok=0; falha=0
linhas_html=""
for t in "$pasta"/*.ofs; do
    [ -e "$t" ] || { echo "nenhum .ofs em $pasta" >&2; exit 2; }
    nome="$(basename "$t" .ofs)"
    esperado="$pasta/$nome.expected"
    total=$((total + 1))
    motivo=""
    if [ ! -f "$esperado" ]; then
        motivo="sem $nome.expected"
    else
        (cd "$pasta" && timeout 600 ofs run "$t" < /dev/null > "$tmp/out" 2>&1)
        rc=$?
        if [ "$rc" -ne 0 ]; then
            motivo="ofs run saiu com codigo $rc"
        fi
        diff -u --label "esperado/$nome.expected" --label "obtido/$nome" "$esperado" "$tmp/out" > "$tmp/diff"
        [ -s "$tmp/diff" ] && motivo="${motivo:+$motivo; }saida diferente"
    fi
    if [ -z "$motivo" ]; then
        ok=$((ok + 1))
        echo "OK     $nome"
        linhas_html+="<tr class=ok><td>$(echo "$nome" | esc)</td><td>ok</td></tr>"$'\n'
    else
        falha=$((falha + 1))
        echo "FALHA  $nome ($motivo)"
        [ -s "$tmp/diff" ] && cat "$tmp/diff"
        [ -f "$esperado" ] || : > "$tmp/diff"
        linhas_html+="<tr class=falha><td>$(echo "$nome" | esc)</td><td>$(echo "$motivo" | esc)</td></tr>"$'\n'
        linhas_html+="<tr><td colspan=2><pre>$(cat "$tmp/diff" 2>/dev/null | esc)</pre></td></tr>"$'\n'
    fi
done

echo
echo "Resumo: $total arquivos, $ok ok, $falha falha"

if [ -n "$saida_html" ]; then
    cat > "$saida_html" <<HTML
<!doctype html>
<html lang="pt-br"><head><meta charset="utf-8"><title>testrep</title>
<style>body{font-family:sans-serif;margin:16px}table{border-collapse:collapse;width:100%}
td{border-bottom:1px solid #ccc;padding:4px;vertical-align:top}.falha td:first-child{color:#b00}
.ok td:first-child{color:#080}pre{background:#f4f4f4;overflow-x:auto;padding:8px}</style></head>
<body><h1>testrep: $total arquivos, $ok ok, $falha falha</h1>
<table>
$linhas_html</table></body></html>
HTML
fi

[ "$falha" -eq 0 ]
