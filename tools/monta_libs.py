"""Monta o layout ~/.ofs/libs para as suites: pacotes listados em [deps] de qualquer pacotes/*/ofs.claim.

Uso: python3 tools/monta_libs.py [RAIZ] [DESTINO]
  RAIZ    raiz do repositorio (padrao: a pasta acima de tools/)
  DESTINO pasta de libs (padrao: ~/.ofs/libs)
"""
import shutil
import sys
from pathlib import Path

RAIZ_PADRAO = Path(__file__).resolve().parent.parent


def le_claim(caminho):
    """Le o ofs.claim (chave = valor, secoes [nome]) e devolve {secao: {chave: valor}}."""
    secoes = {"": {}}
    atual = secoes[""]
    for num, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        if linha.startswith("[") and linha.endswith("]"):
            atual = secoes.setdefault(linha[1:-1].strip(), {})
            continue
        if "=" not in linha:
            raise ValueError(f"{caminho}:{num}: linha sem '=': {linha!r}")
        chave, valor = linha.split("=", 1)
        atual[chave.strip()] = valor.strip()
    return secoes


def pacotes_da_raiz(raiz):
    """Mapeia nome -> claim lido, para cada pasta em pacotes/ que tenha ofs.claim."""
    return {
        p.parent.name: le_claim(p)
        for p in sorted((raiz / "pacotes").glob("*/ofs.claim"))
    }


def dependencias(claims):
    """Uniao das chaves de [deps] de todos os pacotes (fecha sob dependencia por construcao)."""
    nomes = set()
    for claim in claims.values():
        nomes.update(claim.get("deps", {}).keys())
    return sorted(nomes)


def monta(raiz, destino):
    claims = pacotes_da_raiz(raiz)
    for nome in dependencias(claims):
        if nome not in claims:
            raise ValueError(f"dependencia {nome!r} nao tem pacotes/{nome}/ofs.claim")
        pasta = raiz / "pacotes" / nome
        main = claims[nome][""].get("main")
        if not main or not (pasta / main).is_file():
            raise ValueError(f"{nome}: main {main!r} ausente em pacotes/{nome}")
        alvo = destino / nome
        alvo.mkdir(parents=True, exist_ok=True)
        shutil.copytree(pasta / "lib", alvo / "lib", dirs_exist_ok=True)
        for arq in ("ofs.claim", "LICENSE"):
            shutil.copy2(pasta / arq, alvo / arq)
        (destino / f"{nome}.ofs").write_text(
            f"attach {{F:{nome}/{main}}}\n", encoding="utf-8"
        )
    return dependencias(claims)


def main(argv):
    raiz = Path(argv[0]).resolve() if len(argv) > 0 else RAIZ_PADRAO
    destino = Path(argv[1]).expanduser().resolve() if len(argv) > 1 else Path.home() / ".ofs" / "libs"
    try:
        nomes = monta(raiz, destino)
    except (OSError, ValueError) as erro:
        print(f"monta_libs: {erro}", file=sys.stderr)
        return 1
    print(f"monta_libs: {len(nomes)} pacote(s) em {destino}: {', '.join(nomes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
