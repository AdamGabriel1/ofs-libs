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
[ -n "${SSH_AUTH_SOCK:-}" ] || { echo "ERRO: ssh-agent não está acessível (SSH_AUTH_SOCK vazio); rode: ssh-add -c ${CHAVE_PUB%.pub}"; exit 1; }
fp_chave="$(ssh-keygen -lf "$CHAVE_PUB" 2>/dev/null | awk '{print $2}')"
[ -n "$fp_chave" ] || { echo "ERRO: não consegui ler a chave pública $CHAVE_PUB"; exit 1; }
agentes="$(ssh-add -l 2>/dev/null || true)"  # sem pipe: evita falso negativo com pipefail
case "$agentes" in *"$fp_chave"*) ;; *) echo "ERRO: chave de release não está no ssh-agent; rode: ssh-add -c ${CHAVE_PUB%.pub}"; exit 1 ;; esac

versao="$(sed -n 's/^version *= *//p' "$pasta/ofs.claim" | tr -d '[:space:]')"
echo "== $pacote $versao"
existe="$(python3 -c 'import json,sys; print(any(p["name"] == sys.argv[2] and sys.argv[3] in p["versions"] for p in json.load(open(sys.argv[1], encoding="utf-8"))["packages"]))' "$RAIZ/registry.json" "$pacote" "$versao")"
[ "$existe" = False ] || { echo "ERRO: $pacote $versao já está no registro; suba a versão no ofs.claim"; exit 1; }

if [ -n "$(git -C "$RAIZ" status --porcelain -- "pacotes/$pacote" registry.json)" ]; then
    echo "ERRO: há alterações não commitadas em pacotes/$pacote ou registry.json"; exit 1
fi

echo "-- testes do pacote"
bash "$pasta/tests/run.sh" > /dev/null || { echo "ERRO: testes do pacote falharam"; exit 1; }
echo "-- validador do registro"
python3 "$RAIZ/tools/valida_registro.py" > /dev/null || { python3 "$RAIZ/tools/valida_registro.py"; echo "ERRO: validador do registro falhou"; exit 1; }

dist="$(mktemp -d)"
release_criada=0; registro_ok=0
limpa() {
    rm -rf "$dist"
    if [ "$release_criada" -eq 1 ] && [ "$registro_ok" -eq 0 ]; then
        echo "ERRO: registro não atualizado; removendo a release $tag"
        gh release delete "$tag" --repo "$REPO" --yes --cleanup-tag > /dev/null 2>&1 || echo "ATENÇÃO: remova a release $tag manualmente"
    fi
}
trap limpa EXIT
echo "-- empacotar (ofs quarry publish)"
(cd "$pasta" && ofs quarry publish --out "$dist" > "$dist/publish.log" 2>&1) || { cat "$dist/publish.log"; echo "ERRO: ofs quarry publish falhou"; exit 1; }
tar="$dist/$pacote-$versao.tar.gz"
[ -f "$tar" ] || { echo "ERRO: $tar não foi gerado"; cat "$dist/publish.log"; exit 1; }
sha="$(sha256sum "$tar" | cut -d' ' -f1)"
tamanho="$(stat -c %s "$tar")"
echo "   sha256 $sha  size $tamanho"

echo "-- assinar"
ssh-keygen -Y sign -f "$CHAVE_PUB" -n ofs-quarry "$tar" > /dev/null || { echo "ERRO: falha ao assinar o pacote"; exit 1; }
sig="$tar.sig"
echo "-- conferir assinatura contra keys/allowed_signers"
ssh-keygen -Y verify -f "$RAIZ/keys/allowed_signers" -I ofs-libs -n ofs-quarry -s "$sig" < "$tar" > /dev/null || { echo "ERRO: assinatura do pacote não confere com keys/allowed_signers"; exit 1; }
echo "   assinatura OK"

if [ "$confirmar" -ne 1 ]; then
    echo
    echo "Dry-run: nada foi enviado. Arquivos prontos em $dist (apagados ao sair)."
    echo "Para publicar de verdade, faça o commit e o push do pacote, carregue a chave"
    echo "com confirmação por uso (ssh-add -c ${CHAVE_PUB%.pub}) e rode:"
    echo "  tools/publica.sh $pacote --confirmar"
    echo "Ao terminar: ssh-add -d ${CHAVE_PUB%.pub}"
    exit 0
fi

commit="$(git -C "$RAIZ" rev-parse HEAD)"
git -C "$RAIZ" fetch origin --quiet
remotos="$(git -C "$RAIZ" branch -r --contains "$commit" 2>/dev/null)" || remotos=""
if [ -z "$remotos" ]; then
    echo "ERRO: o commit $commit ainda não está no remoto. Faça push antes."; exit 1
fi
tag="quarry-$pacote-$versao"
if gh release view "$tag" --repo "$REPO" > /dev/null 2>&1; then
    echo "ERRO: a release $tag já existe no GitHub"; exit 1
fi
echo "-- release $tag em $commit"
if gh release create "$tag" "$tar" "$sig" --repo "$REPO" --target "$commit" \
    --title "$tag" --notes "Publicação do pacote $pacote $versao no Quarry (assinada com ofs-libs release)." > /dev/null; then
    release_criada=1
else
    # Pode ter criado a release antes de falhar (ex.: erro de rede no fim): se existir, o trap a remove.
    if gh release view "$tag" --repo "$REPO" > /dev/null 2>&1; then release_criada=1; fi
    echo "ERRO: falha ao criar a release $tag"; exit 1
fi

echo "-- atualizar registry.json"
python3 - "$RAIZ" "$pacote" "$versao" "$sha" "$tamanho" "$REPO" <<'PY'
import json, os, sys, datetime, pathlib
raiz, nome, ver, sha, size, repo = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
claim, deps, secao = {}, {}, ""
for linha in (raiz / "pacotes" / nome / "ofs.claim").read_text(encoding="utf-8").splitlines():
    if linha.strip().startswith("["):
        secao = linha.strip()
    elif "=" in linha and not linha.lstrip().startswith("#"):
        k, v = linha.split("=", 1)
        if secao == "":
            claim[k.strip()] = v.strip()
        elif secao == "[deps]":
            deps[k.strip()] = v.strip()
reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
canal = claim.get("channel", "beta")
arq = f"{nome}-{ver}.tar.gz"
entrada = {
    "name": nome, "description": claim["description"], "author": claim["author"], "license": claim["license"],
    "tags": [t.strip() for t in claim.get("tags", "").split(",") if t.strip()],
    "channels": {"beta": ver, "latest": ver},
    "versions": {ver: {
        "date": datetime.date.today().isoformat(), "channel": canal, "main": claim["main"], "file": arq,
        "url": f"https://github.com/{repo}/releases/download/quarry-{nome}-{ver}/{arq}",
        "sha256": sha, "size": size}},
}
if deps:
    entrada["versions"][ver]["deps"] = deps
atual = next((p for p in reg["packages"] if p["name"] == nome), None)
if atual is None:
    reg["packages"].append(entrada)
else:  # versão nova: as anteriores continuam no registro
    if ver in atual["versions"]:
        sys.exit(f"ERRO: {nome} {ver} já está no registro")
    entrada["versions"] = {**atual["versions"], **entrada["versions"]}
    atual.update(entrada)
reg["updated"] = datetime.date.today().isoformat()
tmp = raiz / "registry.json.tmp"  # escrita atomica: o registro nunca fica meio escrito
with open(tmp, "w", encoding="utf-8") as f:
    json.dump(reg, f, ensure_ascii=False, indent=2); f.write("\n")
os.replace(tmp, raiz / "registry.json")
for fora in (raiz / "catalogo" / "nao-registrados.json", raiz / "catalogo" / "versoes-pendentes.json"):
    if not fora.exists():
        continue
    lista = [i for i in json.loads(fora.read_text(encoding="utf-8")) if i.get("name") != nome]
    with open(fora, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2); f.write("\n")
PY
echo "-- assinar registry.json (namespace ofs-quarry-registro)"
rm -f "$RAIZ/registry.json.sig"
if ! ssh-keygen -Y sign -f "$CHAVE_PUB" -n ofs-quarry-registro "$RAIZ/registry.json" > /dev/null \
    || ! python3 "$RAIZ/tools/verifica_registro_assinado.py" > /dev/null; then
    echo "ERRO: falha na assinatura do registro; release $tag criada e registry.json alterado; reverta manualmente"
    registro_ok=1  # sem remocao automatica da release: o registro local ja foi alterado
    exit 1
fi
registro_ok=1
python3 "$RAIZ/tools/valida_registro.py" > /dev/null
python3 "$RAIZ/tools/verifica_releases.py" --pacote "$pacote"
echo "Pronto. Agora: python3 tools/gera_status.py, commit de registry.json, registry.json.sig e catalogo/, e push."
echo "Ao terminar: ssh-add -d ${CHAVE_PUB%.pub}"
