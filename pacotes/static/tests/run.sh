#!/usr/bin/env bash
# Suite do static. Criterio e funcoes comuns em ../../../tests/suite_lib.sh.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"

# Diretorio temporario para os fixtures; test_static.ofs grava os arquivos dentro dele.
STATIC_TMP="$(mktemp -d)"
trap 'rm -rf "$STATIC_TMP"' EXIT
mkdir -p "$STATIC_TMP/pub/sub"
# Pasta FORA da servida, com um segredo, e links simbolicos: dois que saem de pub/ (devem dar 404)
# e um interno (deve continuar valido). Os alvos internos sao criados pelo test_static.ofs.
mkdir -p "$STATIC_TMP/fora"
printf 'SEGREDO' > "$STATIC_TMP/fora/segredo.txt"
ln -s ../fora/segredo.txt "$STATIC_TMP/pub/vaza.txt"
ln -s ../fora "$STATIC_TMP/pub/linkdir"
ln -s sub/x.txt "$STATIC_TMP/pub/ok.txt"
# Link absoluto para fora (outro jeito de sair da pasta), FIFO dentro de pub (nao pode travar a leitura)
# e arquivo de 16 MiB + 1 byte (acima do teto: 404).
ln -s "$STATIC_TMP/fora/segredo.txt" "$STATIC_TMP/pub/abs.txt"
mkfifo "$STATIC_TMP/pub/fifo"
head -c 16777217 /dev/zero > "$STATIC_TMP/pub/grande.bin"
printf '\211PNG\0\001\0fim' > "$STATIC_TMP/pub/foto.png"
export STATIC_TMP

suite_padrao_tests "$here"
