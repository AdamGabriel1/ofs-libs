#!/usr/bin/env python3
"""Confere a assinatura de registry.json (registry.json.sig, namespace ofs-quarry-registro) e,
com --base, que o canal `latest` de nenhum pacote regrediu em relação ao registro de referência.

Uso: python3 tools/verifica_registro_assinado.py [--base CAMINHO_REGISTRO_ANTERIOR]
Sem rede; precisa de `ssh-keygen`. Sai com 1 se a assinatura não bater ou se houver regressão.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NAMESPACE = "ofs-quarry-registro"


def assinatura_ok(registro: Path, sig: Path, assinantes: Path) -> bool:
    if not sig.is_file():
        return False
    try:
        r = subprocess.run(
            ["ssh-keygen", "-Y", "verify", "-f", str(assinantes), "-I", "ofs-libs",
             "-n", NAMESPACE, "-s", str(sig)],
            input=registro.read_bytes(), capture_output=True,
        )
    except OSError:  # ssh-keygen ausente: conta como assinatura não verificada, sem traceback
        return False
    return r.returncode == 0


def versao(s: str) -> tuple:
    partes = []
    for p in str(s).split("."):
        partes.append(int(p) if p.isdigit() else 0)
    return tuple(partes)


def regressoes(atual: dict, base: dict) -> list[str]:
    antigo = {p["name"]: p.get("channels", {}).get("latest") for p in base.get("packages", [])}
    erros = []
    for p in atual.get("packages", []):
        nome = p["name"]
        ant = antigo.get(nome)
        novo = p.get("channels", {}).get("latest")
        if ant and novo and versao(novo) < versao(ant):
            erros.append(f"{nome}: canal latest regrediu de {ant} para {novo}")
    return erros


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="registry.json de referência (ex.: o da main) para checar regressão")
    ap.add_argument("--registro", default=str(RAIZ / "registry.json"))
    ap.add_argument("--assinantes", default=str(RAIZ / "keys" / "allowed_signers"))
    args = ap.parse_args(argv)
    reg = Path(args.registro)
    erros = []
    if not assinatura_ok(reg, Path(str(reg) + ".sig"), Path(args.assinantes)):
        erros.append("assinatura de registry.json inválida ou ausente (registry.json.sig)")
    if args.base:
        base = json.loads(Path(args.base).read_text(encoding="utf-8"))
        erros += regressoes(json.loads(reg.read_text(encoding="utf-8")), base)
    for e in erros:
        print("ERRO", e)
    if not erros:
        print("OK registry.json assinado" + (" e sem regressão de latest" if args.base else ""))
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
