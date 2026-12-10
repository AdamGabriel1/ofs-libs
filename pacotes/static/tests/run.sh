#!/usr/bin/env bash
# Suite do static. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

# Diretorio temporario para os fixtures; test_static.ofs grava os arquivos dentro dele.
STATIC_TMP="$(mktemp -d)"
trap 'rm -rf "$STATIC_TMP"' EXIT
mkdir -p "$STATIC_TMP/pub/sub"
export STATIC_TMP

suite_padrao_tests "$here"
