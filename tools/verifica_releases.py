#!/usr/bin/env python3
"""Baixa cada versão do registro e confere sha256, size e a assinatura (.sig) contra keys/allowed_signers.
Na versão do ofs.claim, confere também se lib/ é igual ao publicado: código novo pede versão nova.

Uso: python3 tools/verifica_releases.py [--pacote NOME]
Precisa de rede e de `ssh-keygen`. Sai com 1 se alguma release não bater.
Usado pelo job `releases` da CI.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from valida_registro import NOME_RE, le_claim  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
ASSINANTES = RAIZ / "keys" / "allowed_signers"
SEMVER_RE = r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?"
CAMPOS_RELEASE = ("url", "sha256", "size")


def baixa(url: str, destino: Path) -> None:
    with urllib.request.urlopen(url, timeout=60) as r, open(destino, "wb") as f:
        f.write(r.read())


def obtem(nome: str, ver: str, v: dict, tmp: Path) -> Path:
    """Devolve o tarball. Com OFS_RELEASES_CACHE, reaproveita o arquivo já baixado se o sha256 bater.

    O cache nunca dispensa conferir: sha256, size e assinatura são checados em seguida, de novo.
    """
    arq = tmp / f"{nome}-{ver}.tar.gz"
    cache = os.environ.get("OFS_RELEASES_CACHE")
    if cache:
        cdir = Path(os.path.expanduser(cache))
        cached = cdir / arq.name
        if cached.is_file() and (cdir / (arq.name + ".sig")).is_file():
            if hashlib.sha256(cached.read_bytes()).hexdigest() == v["sha256"]:
                shutil.copy(cached, arq)
                shutil.copy(cdir / (arq.name + ".sig"), Path(str(arq) + ".sig"))
                return arq
    baixa(v["url"], arq)
    baixa(v["url"] + ".sig", Path(str(arq) + ".sig"))
    return arq


def grava_cache(arq: Path, cache: str) -> None:
    cdir = Path(os.path.expanduser(cache))
    cdir.mkdir(parents=True, exist_ok=True)
    shutil.copy(arq, cdir / arq.name)
    shutil.copy(Path(str(arq) + ".sig"), cdir / (arq.name + ".sig"))


def confere(nome: str, ver: str, v: dict, tmp: Path) -> list[str]:
    if not (re.fullmatch(NOME_RE, nome) and re.fullmatch(SEMVER_RE, ver)
            and str(v.get("url", "")).startswith("https://")):
        return [f"{nome!r} {ver!r}: nome ou versão inválidos, ou url que não é https://"]
    faltam = [c for c in CAMPOS_RELEASE if c not in v]
    if faltam:
        return [f"{nome} {ver}: registro sem {', '.join(faltam)}"]
    erros = []
    try:
        arq = obtem(nome, ver, v, tmp)
    except Exception as e:  # rede ou release inexistente
        return [f"{nome} {ver}: falha ao baixar ({e})"]
    dados = arq.read_bytes()
    if hashlib.sha256(dados).hexdigest() != v["sha256"]:
        erros.append(f"{nome} {ver}: sha256 não bate com o registro")
    if len(dados) != v["size"]:
        erros.append(f"{nome} {ver}: size {len(dados)} ≠ {v['size']}")
    r = subprocess.run(
        ["ssh-keygen", "-Y", "verify", "-f", str(ASSINANTES), "-I", "ofs-libs",
         "-n", "ofs-quarry", "-s", str(arq) + ".sig"],
        input=dados, capture_output=True,
    )
    if r.returncode != 0:
        erros.append(f"{nome} {ver}: assinatura inválida para allowed_signers")
    cache = os.environ.get("OFS_RELEASES_CACHE")
    if cache and not erros:  # só o que passou na verificação entra no cache
        grava_cache(arq, cache)
    return erros


def lib_diferente(nome: str, ver: str, arq: Path, raiz: Path) -> list[str]:
    """Arquivos de lib/ do repositório que diferem do tarball da mesma versão."""
    pasta = raiz / "pacotes" / nome
    claim = pasta / "ofs.claim"
    if not claim.is_file() or le_claim(claim)[""].get("version") != ver:
        return []
    with tarfile.open(arq) as t:  # só lê em memória, nada é extraído em disco
        publicado = {m.name.removeprefix("./"): t.extractfile(m).read() for m in t if m.isfile()}
    publicado = {k: v for k, v in publicado.items() if k.startswith("lib/")}
    local = {p.relative_to(pasta).as_posix(): p.read_bytes() for p in (pasta / "lib").rglob("*") if p.is_file()}
    return sorted(k for k in publicado.keys() | local.keys() if publicado.get(k) != local.get(k))


def main(argv=None) -> int:
    global ASSINANTES
    ap = argparse.ArgumentParser()
    ap.add_argument("--pacote")
    ap.add_argument("--assinantes", help="allowed_signers de referência (padrão: keys/allowed_signers deste repositório)")
    args = ap.parse_args(argv)
    if args.assinantes:
        ASSINANTES = Path(args.assinantes)
    try:
        reg = json.loads((RAIZ / "registry.json").read_text(encoding="utf-8"))
        alvos = [p for p in reg["packages"] if not args.pacote or p["name"] == args.pacote]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"ERRO ao ler o registro: {e}")
        return 1
    erros: list[str] = []
    if args.pacote and not alvos:  # nome errado não pode passar como "tudo ok"
        print(f"ERRO pacote {args.pacote!r} não está no registro")
        return 1
    with tempfile.TemporaryDirectory() as t:
        for p in alvos:
            for ver, v in p["versions"].items():
                novos = confere(p["name"], ver, v, Path(t))
                if not novos:
                    mudou = lib_diferente(p["name"], ver, Path(t) / f"{p['name']}-{ver}.tar.gz", RAIZ)
                    if mudou:
                        novos = [f"{p['name']} {ver}: {', '.join(mudou)} difere do publicado; suba a versão no "
                                 "ofs.claim e registre em catalogo/versoes-pendentes.json"]
                erros += novos
                print(f"{'FALHOU' if novos else 'ok'} {p['name']} {ver}")
    for e in erros:
        print("ERRO", e)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
