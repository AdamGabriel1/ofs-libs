#!/usr/bin/env bash
# Suite da biblioteca de compressao (ADR 0001, secao 5). Padrao de regex/tests/run.sh:
# roda cada test_*.ofs com `ofs run`, conta PASS e falha se houver FAIL ou codigo diferente de 0.
# A interoperabilidade (test_interop.ofs) precisa de python3: gera os fixtures com python3 -I
# antes da suite e confere, depois, os arquivos que a biblioteca gravou.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
source "$here/../../../tests/suite_lib.sh"   # define OFSCC_MAX_CPU_SECONDS=900 (ver suite_lib.sh)
fail=0

tmp=""
if command -v python3 >/dev/null 2>&1; then
    tmp="$(mktemp -d)"
    trap 'rm -rf "$tmp"' EXIT
    export OFS_INTEROP_DIR="$tmp"
    python3 -I - "$tmp" <<'PY' || { echo "FAIL interop (gerar fixtures)"; fail=1; }
import sys, os, zlib, gzip, random
d = sys.argv[1]
rnd = random.Random(20261204)
vocab = ["ofs", "compressao", "zlib", "gzip", "bloco", "huffman", "stone", "byte", "a", "de", "o", "e"]
texto = " ".join(rnd.choice(vocab) for _ in range(40000)).encode()[: 200 * 1024]
x = 12345
lcg = bytearray()
for _ in range(65536):
    x = (x * 1103515245 + 12345) % 2147483648
    lcg.append((x >> 16) & 255)
casos = {
    "vazio": b"",
    "um": b"x",
    "a258": b"a" * 258,
    "pad4096": b"abcdefgh" * 512,
    "lcg65536": bytes(lcg),
    "texto200k": texto,
}
for nome, data in casos.items():
    open(os.path.join(d, nome + ".in"), "wb").write(data)
    open(os.path.join(d, nome + ".zlib"), "wb").write(zlib.compress(data, 9))
    open(os.path.join(d, nome + ".gz"), "wb").write(gzip.compress(data, mtime=0))
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    open(os.path.join(d, nome + ".raw"), "wb").write(c.compress(data) + c.flush())
PY
else
    echo "SKIP interop (sem python3)"
fi

for t in "$here"/test_*.ofs; do
    name="$(basename "$t" .ofs)"
    if [ "$name" = "test_interop" ] && [ -z "$tmp" ]; then
        continue
    fi
    suite_run_test "$t" 1 || fail=1
done

if [ -n "$tmp" ]; then
    python3 -I - "$tmp" <<'PY' || fail=1
import sys, os, zlib, gzip
d = sys.argv[1]
casos = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".in"))
bad = 0
for nome in casos:
    data = open(os.path.join(d, nome + ".in"), "rb").read()
    checks = [
        ("zlib", lambda b: zlib.decompress(b)),
        ("gz", lambda b: gzip.decompress(b)),
        ("raw", lambda b: zlib.decompressobj(-15).decompress(b)),
    ]
    for ext, fn in checks:
        nome_arq = nome + ".ours." + ext
        caminho = os.path.join(d, nome_arq)
        try:
            ok = os.path.exists(caminho) and fn(open(caminho, "rb").read()) == data
        except Exception:
            ok = False
        if ok:
            print("PASS interop python confere " + nome_arq)
        else:
            print("FAIL interop python confere " + nome_arq)
            bad = 1
sys.exit(bad)
PY
    if [ $? -ne 0 ]; then fail=1; fi
fi

exit $fail
