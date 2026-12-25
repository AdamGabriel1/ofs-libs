#!/usr/bin/env python3
"""Gera catalogo/status.json (a situação de cada pasta de pacotes/) e a lista de pacotes do README.md.

Uso: python3 tools/gera_status.py           # escreve catalogo/status.json e o trecho do README
     python3 tools/gera_status.py --checar  # sai com 1 se um dos dois estiver desatualizado
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from valida_registro import le_claim  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
INICIO, FIM = "<!-- pacotes:inicio (gerado por tools/gera_status.py) -->", "<!-- pacotes:fim -->"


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


def readme(raiz: Path) -> str:
    """README.md com a lista de pacotes por categoria. Cada pasta de pacotes/ tem de estar em uma categoria."""
    texto = (raiz / "README.md").read_text(encoding="utf-8")
    categorias = json.loads((raiz / "catalogo" / "categorias.json").read_text(encoding="utf-8"))
    pastas = {p.name for p in (raiz / "pacotes").iterdir() if p.is_dir() and not p.name.startswith(".")}
    listados = [n for c in categorias for n in c["pacotes"]]
    erradas = pastas.symmetric_difference(listados) | {n for n in listados if listados.count(n) > 1}
    if erradas:
        raise ValueError(f"cada pacote vai em uma categoria de catalogo/categorias.json: {', '.join(sorted(erradas))}")
    linhas = []
    for c in categorias:
        linhas += [f"### {c['nome']['pt-BR']}", ""]
        for n in sorted(c["pacotes"]):
            linhas.append(f"- [`{n}`](pacotes/{n}/): {claim_campos(raiz / 'pacotes' / n).get('description', '')}")
        linhas.append("")
    antes, resto = texto.split(INICIO)
    return antes + INICIO + "\n\n" + "\n".join(linhas) + "\n" + FIM + resto.split(FIM)[1]


def main(raiz: Path | None = None) -> int:
    raiz = raiz or RAIZ  # padrão só sem raiz recebida; RAIZ lido em runtime
    alvo = raiz / "catalogo" / "status.json"
    try:
        novo = conteudo(raiz)
        leia = raiz / "README.md"
        novo_leia = readme(raiz) if leia.exists() else None
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"ERRO ao gerar o status: {e}")
        return 1
    if "--checar" in sys.argv:
        atual = alvo.read_text(encoding="utf-8") if alvo.exists() else ""
        if atual != novo:
            print("ERRO catalogo/status.json desatualizado: rode python3 tools/gera_status.py")
            return 1
        if novo_leia is not None and leia.read_text(encoding="utf-8") != novo_leia:
            print("ERRO lista de pacotes do README.md desatualizada: rode python3 tools/gera_status.py")
            return 1
        print("OK catalogo/status.json e README.md em dia")
        return 0
    alvo.write_text(novo, encoding="utf-8")
    if novo_leia is not None:
        leia.write_text(novo_leia, encoding="utf-8")
    print(f"escrito {alvo.relative_to(raiz)} ({len(json.loads(novo))} pasta(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
