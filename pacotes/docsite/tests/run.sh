#!/usr/bin/env bash
# Suite do docsite. Roda tests/test_docsite.ofs com uma pasta temporaria (removida ao fim) e sai com 1 se o teste falhar.
# OFS_CRYSTALLIZE=0: mesmo cuidado do suite_lib.sh (cache de bibliotecas compiladas do ofs).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export OFS_CRYSTALLIZE=0 NO_COLOR=1
# O teste usa caminhos relativos a pacotes/docsite/ (lê os README dos pacotes irmaos).
if (cd "$here/.." && timeout 600 ofs run tests/test_docsite.ofs -- "$tmp" < /dev/null); then
    echo "PASS test_docsite"
else
    echo "FALHA test_docsite: ofs run terminou com erro"
    exit 1
fi
