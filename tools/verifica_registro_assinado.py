#!/usr/bin/env python3
"""Confere a assinatura de registry.json (registry.json.sig, namespace ofs-quarry-registro) e,
com --base, que nenhum pacote sumiu e que o canal `latest` de nenhum pacote regrediu em relação ao registro de referência.

Uso: python3 tools/verifica_registro_assinado.py [--base CAMINHO_REGISTRO_ANTERIOR] [--assinantes ALLOWED_SIGNERS]
--assinantes: a CI passa o keys/allowed_signers da base (não do PR); padrão é o keys/ da árvore atual.
Sem rede; precisa de `ssh-keygen`. Sai com 1 se a assinatura não bater ou se houver regressão.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NAMESPACE = "ofs-quarry-registro"


def assinatura_ok(registro: Path, sig: Path, assinantes: Path) -> bool:
    if not sig.is_file():
        return False
    r = subprocess.run(
        ["ssh-keygen", "-Y", "verify", "-f", str(assinantes), "-I", "ofs-libs",
         "-n", NAMESPACE, "-s", str(sig)],
        input=registro.read_bytes(), capture_output=True,
    )
    return r.returncode == 0


def versao(s: str) -> tuple:
    """Chave de ordem semver: 1.2 == 1.2.0 e pré-release (1.0.0-rc1) vem antes de 1.0.0."""
    m = re.fullmatch(r"(\d+)(?:\.(\d+))?(?:\.(\d+))?(?:-([0-9A-Za-z.-]+))?", str(s))
    if not m:
        raise ValueError(f"versão inválida: {s!r}")
    numeros = tuple(int(x or 0) for x in m.groups()[:3])
    return numeros + ((0, m.group(4)) if m.group(4) else (1,))


def regressoes(atual: dict, base: dict) -> list[str]:
    por_nome = {p["name"]: p for p in atual.get("packages", [])}
    erros = []
    for p in base.get("packages", []):
        nome = p["name"]
        if nome not in por_nome:
            erros.append(f"{nome}: pacote sumiu do registro")
            continue
        ant = p.get("channels", {}).get("latest")
        if not ant:
            continue
        novo = por_nome[nome].get("channels", {}).get("latest")
        if not novo:
            erros.append(f"{nome}: canal latest sumiu (era {ant})")
        elif versao(novo) < versao(ant):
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
    if shutil.which("ssh-keygen") is None:
        erros.append("ssh-keygen ausente: não dá para conferir a assinatura")
    elif not Path(args.assinantes).is_file():
        erros.append(f"allowed_signers ausente ({args.assinantes}): não há assinante para conferir")
    elif not assinatura_ok(reg, Path(str(reg) + ".sig"), Path(args.assinantes)):
        erros.append("assinatura de registry.json inválida ou ausente (registry.json.sig)")
    try:
        if args.base:
            base = json.loads(Path(args.base).read_text(encoding="utf-8"))
            erros += regressoes(json.loads(reg.read_text(encoding="utf-8")), base)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        erros.append(f"não foi possível comparar com {args.base}: {e}")
    for e in erros:
        print("ERRO", e)
    if not erros:
        print("OK registry.json assinado" + (" e sem regressão de latest" if args.base else ""))
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
