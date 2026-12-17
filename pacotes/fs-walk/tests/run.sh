#!/usr/bin/env bash
# Suite do fs-walk. Monta a arvore de teste em bash (inclusive link simbolico
# e pasta sem permissao) e roda o teste OFS. Criterio em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

# fixture
fixture="$here/tmp_walk"
rm -rf "$fixture"
mkdir -p "$fixture/sub/prof" "$fixture/vazia" "$fixture/fechada"
printf 'aaaaaaaaaa' > "$fixture/a.txt"          # 10 bytes
printf 'bbbbb'     > "$fixture/b.log"           # 5 bytes
printf 'ccccccc'   > "$fixture/sub/c.txt"       # 7
printf 'ddd'       > "$fixture/sub/d.bin"       # 3
printf 'eeeeeeeee' > "$fixture/sub/prof/e.txt"  # 9
printf 'segredo'   > "$fixture/fechada/x.txt"
ln -sfn "$fixture/sub" "$fixture/link"
chmod 000 "$fixture/fechada"
trap 'chmod 755 "$fixture/fechada" 2>/dev/null; rm -rf "$fixture"' EXIT

suite_padrao_tests "$here"

# restaura permissao para a limpeza do trap
chmod 755 "$fixture/fechada" 2>/dev/null
