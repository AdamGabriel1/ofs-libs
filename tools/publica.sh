#!/usr/bin/env bash
# Publica um pacote no Quarry seguindo docs/PROCESSO-DE-RELEASE.md.
#
# Uso:
#   tools/publica.sh <pacote> [--confirmar]
#
# Sem --confirmar roda tudo que é local (testes, empacotar, assinar, conferir a assinatura)
# e NÃO envia nada: não cria release no GitHub nem altera registry.json.
# Com --confirmar faz também a release (tag quarry-<pacote>-<versao>) e a entrada no registro.
#
# Pré-requisitos:
#   - OFS_SOURCE apontando para o repositório do OFS (usado por `ofs quarry publish`).
#   - Chave de release carregada no ssh-agent (SSH_AUTH_SOCK); ver docs/CHAVES.md.
#   - gh autenticado; o commit do pacote precisa estar no remoto antes de --confirmar.
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
REPO="AdamGabriel1/ofs-libs"
CHAVE_PUB="${OFS_RELEASE_PUB:-$HOME/.ssh/ofs-libs-release.pub}"

uso() { sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
[ $# -ge 1 ] || uso
pacote="$1"; confirmar=0
[ "${2:-}" = "--confirmar" ] && confirmar=1

pasta="$RAIZ/pacotes/$pacote"
[ -f "$pasta/ofs.claim" ] || { echo "ERRO: $pasta/ofs.claim não existe"; exit 1; }
[ -n "${OFS_SOURCE:-}" ] || { echo "ERRO: defina OFS_SOURCE=<repo do ofs>"; exit 1; }
[ -n "${SSH_AUTH_SOCK:-}" ] || { echo "ERRO: ssh-agent não está acessível (SSH_AUTH_SOCK vazio)"; exit 1; }

versao="$(sed -n 's/^version *= *//p' "$pasta/ofs.claim" | tr -d '[:space:]')"
echo "== $pacote $versao"

if [ -n "$(git -C "$RAIZ" status --porcelain -- "pacotes/$pacote" registry.json)" ]; then
    echo "ERRO: há alterações não commitadas em pacotes/$pacote ou registry.json"; exit 1
fi

echo "-- testes do pacote"
bash "$pasta/tests/run.sh" > /dev/null
echo "-- validador do registro"
python3 "$RAIZ/tools/valida_registro.py" > /dev/null || { python3 "$RAIZ/tools/valida_registro.py"; exit 1; }

dist="$(mktemp -d)"
trap 'rm -rf "$dist"' EXIT
echo "-- empacotar (ofs quarry publish)"
(cd "$pasta" && ofs quarry publish --out "$dist" > "$dist/publish.log" 2>&1) || { cat "$dist/publish.log"; exit 1; }
tar="$dist/$pacote-$versao.tar.gz"
[ -f "$tar" ] || { echo "ERRO: $tar não foi gerado"; cat "$dist/publish.log"; exit 1; }
sha="$(sha256sum "$tar" | cut -d' ' -f1)"
tamanho="$(stat -c %s "$tar")"
echo "   sha256 $sha  size $tamanho"

echo "-- assinar"
ssh-keygen -Y sign -f "$CHAVE_PUB" -n ofs-quarry "$tar" > /dev/null
sig="$tar.sig"
echo "-- conferir assinatura contra keys/allowed_signers"
ssh-keygen -Y verify -f "$RAIZ/keys/allowed_signers" -I ofs-libs -n ofs-quarry -s "$sig" < "$tar" > /dev/null
echo "   assinatura OK"

if [ "$confirmar" -ne 1 ]; then
    echo
    echo "Dry-run: nada foi enviado. Arquivos prontos em $dist (apagados ao sair)."
    echo "Para publicar de verdade, faça o commit e o push do pacote e rode:"
    echo "  tools/publica.sh $pacote --confirmar"
    exit 0
fi

commit="$(git -C "$RAIZ" rev-parse HEAD)"
if ! git -C "$RAIZ" branch -r --contains "$commit" 2>/dev/null | grep -q .; then
    echo "ERRO: o commit $commit ainda não está no remoto. Faça push antes."; exit 1
fi
tag="quarry-$pacote-$versao"
echo "-- release $tag em $commit"
gh release create "$tag" "$tar" "$sig" --repo "$REPO" --target "$commit" \
    --title "$tag" --notes "Publicação do pacote $pacote $versao no Quarry (assinada com ofs-libs release)." > /dev/null

echo "-- atualizar registry.json"
python3 - "$RAIZ" "$pacote" "$versao" "$sha" "$tamanho" <<'PY'
import json, sys, datetime, pathlib
raiz, nome, ver, sha, size = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
claim = {}
for linha in (raiz / "pacotes" / nome / "ofs.claim").read_text(encoding="utf-8").splitlines():
    if "=" in linha:
        k, v = linha.split("=", 1); claim[k.strip()] = v.strip()
reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
if any(p["name"] == nome for p in reg["packages"]):
    sys.exit(f"ERRO: {nome} já está no registro; adicione só a nova versão manualmente")
canal = claim.get("channel", "beta")
arq = f"{nome}-{ver}.tar.gz"
entrada = {
    "name": nome, "description": claim["description"], "author": claim["author"], "license": claim["license"],
    "tags": [t.strip() for t in claim.get("tags", "").split(",") if t.strip()],
    "channels": {"beta": ver, "latest": ver},
    "versions": {ver: {
        "date": datetime.date.today().isoformat(), "channel": canal, "main": claim["main"], "file": arq,
        "url": f"https://github.com/{'AdamGabriel1/ofs-libs'}/releases/download/quarry-{nome}-{ver}/{arq}",
        "sha256": sha, "size": size}},
}
reg["packages"].append(entrada)
reg["updated"] = datetime.date.today().isoformat()
with open(raiz / "registry.json", "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2); f.write("\n")
fora = raiz / "catalogo" / "nao-registrados.json"
if fora.exists():
    lista = [i for i in json.loads(fora.read_text(encoding="utf-8")) if i.get("name") != nome]
    with open(fora, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2); f.write("\n")
PY
python3 "$RAIZ/tools/valida_registro.py" > /dev/null
python3 "$RAIZ/tools/verifica_releases.py" --pacote "$pacote"
echo "Pronto. Agora: commit do registry.json e de catalogo/nao-registrados.json, e push."
