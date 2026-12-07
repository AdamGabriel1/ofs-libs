#!/usr/bin/env python3
"""Valida registry.json (formato 2 do Quarry) antes de aceitar um pacote novo.

Uso: python3 tools/valida_registro.py [caminho/registry.json]
Sai com 1 se houver erro. Confere a estrutura e, para cada pacote, se pacotes/<nome>/ofs.claim e
o arquivo `main` existem no repositório. Não baixa os tarballs nem recalcula o SHA-256.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CAMPOS_PACOTE = ("name", "description", "author", "license", "tags", "channels", "versions")
CAMPOS_VERSAO = ("date", "channel", "main", "file", "url", "sha256", "size")
CANAIS = ("beta", "latest")


def valida(reg):
    erros = []
    if reg.get("version") != "2":
        erros.append('version deve ser "2"')
    nomes = set()
    for p in reg.get("packages", []):
        nome = p.get("name", "?")
        for c in CAMPOS_PACOTE:
            if c not in p:
                erros.append(f"{nome}: falta o campo '{c}'")
        if nome in nomes:
            erros.append(f"{nome}: nome repetido")
        nomes.add(nome)
        versoes = p.get("versions", {})
        pasta = RAIZ / "pacotes" / str(nome)
        if not (pasta / "ofs.claim").is_file():
            erros.append(f"{nome}: falta pacotes/{nome}/ofs.claim")
        for canal in CANAIS:
            alvo = p.get("channels", {}).get(canal)
            if alvo is None:
                erros.append(f"{nome}: canal '{canal}' ausente")
            elif alvo not in versoes:
                erros.append(f"{nome}: canal '{canal}' aponta para versão inexistente {alvo}")
        for ver, v in versoes.items():
            for c in CAMPOS_VERSAO:
                if c not in v:
                    erros.append(f"{nome} {ver}: falta o campo '{c}'")
            if not str(v.get("url", "")).startswith("https://"):
                erros.append(f"{nome} {ver}: url deve começar com https://")
            if not re.fullmatch(r"[0-9a-f]{64}", str(v.get("sha256", ""))):
                erros.append(f"{nome} {ver}: sha256 inválido")
            if not isinstance(v.get("size"), int):
                erros.append(f"{nome} {ver}: size deve ser inteiro")
            if "main" in v and not (pasta / v["main"]).is_file():
                erros.append(f"{nome} {ver}: main {v['main']} não existe em pacotes/{nome}/")
    return erros


def main():
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "registry.json"
    try:
        reg = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERRO ao ler {caminho}: {e}")
        return 1
    erros = valida(reg)
    for e in erros:
        print("ERRO", e)
    if not erros:
        print(f"OK {len(reg.get('packages', []))} pacote(s) em {caminho.name}")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
