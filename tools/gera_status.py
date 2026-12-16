#!/usr/bin/env python3
"""Gera catalogo/status.json: a situação de cada pasta de pacotes/ (publicado, fora do registro ou sem situação).

Uso: python3 tools/gera_status.py           # escreve catalogo/status.json
     python3 tools/gera_status.py --checar  # sai com 1 se o arquivo commitado estiver desatualizado
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from valida_registro import le_claim  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent


def claim_campos(pasta: Path) -> dict:
    arq = pasta / "ofs.claim"
    return le_claim(arq)[""] if arq.is_file() else {}


def gera(raiz: Path = RAIZ) -> list[dict]:
    reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
    no_registro = {p.get("name"): p for p in reg.get("packages", [])}
    arq_fora = raiz / "catalogo" / "nao-registrados.json"
    fora = {i.get("name"): i for i in json.loads(arq_fora.read_text(encoding="utf-8"))} if arq_fora.exists() else {}
    itens = []
    for pasta in sorted((raiz / "pacotes").iterdir()):
        if not pasta.is_dir() or pasta.name.startswith("."):
            continue
        nome = pasta.name
        claim = claim_campos(pasta)
        if nome in no_registro:
            p = no_registro[nome]
            situacao = "publicado"
            canais = p.get("channels", {})
            motivo = ""
            versoes = sorted(p.get("versions", {}))
        else:
            situacao = "fora do registro" if nome in fora else "sem situação"
            canais = {}
            motivo = fora.get(nome, {}).get("motivo", "")
            versoes = []
        itens.append({
            "name": nome,
            "versao_claim": claim.get("version", ""),
            "situacao": situacao,
            "canal_latest": canais.get("latest", ""),
            "canal_beta": canais.get("beta", ""),
            "versoes_publicadas": versoes,
            "licenca": claim.get("license", ""),
            "motivo": motivo,
        })
    return itens


def conteudo(raiz: Path = RAIZ) -> str:
    return json.dumps(gera(raiz), ensure_ascii=False, indent=2) + "\n"


def main(raiz: Path | None = None) -> int:
    raiz = raiz or RAIZ  # padrão só sem raiz recebida; RAIZ lido em runtime
    alvo = raiz / "catalogo" / "status.json"
    try:
        novo = conteudo(raiz)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"ERRO ao gerar o status: {e}")
        return 1
    if "--checar" in sys.argv:
        atual = alvo.read_text(encoding="utf-8") if alvo.exists() else ""
        if atual != novo:
            print("ERRO catalogo/status.json desatualizado: rode python3 tools/gera_status.py")
            return 1
        print("OK catalogo/status.json em dia")
        return 0
    alvo.write_text(novo, encoding="utf-8")
    print(f"escrito {alvo.relative_to(raiz)} ({len(json.loads(novo))} pasta(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
