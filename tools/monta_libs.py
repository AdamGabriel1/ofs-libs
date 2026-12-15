"""Monta o layout ~/.ofs/libs para as suites: pacotes listados em [deps] de qualquer pacotes/*/ofs.claim.

Uso: python3 tools/monta_libs.py [RAIZ] [DESTINO]
  RAIZ    raiz do repositorio (padrao: a pasta acima de tools/)
  DESTINO pasta de libs (padrao: ~/.ofs/libs)
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from valida_registro import NOME_RE, caminho_seguro, le_claim  # noqa: E402

RAIZ_PADRAO = Path(__file__).resolve().parent.parent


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


def _tem_link(pasta):
    # Link dentro do pacote poderia copiar arquivo de fora da pasta: recusa em vez de seguir.
    alvos = [pasta / "lib", pasta / "ofs.claim", pasta / "LICENSE", *(pasta / "lib").rglob("*")]
    return any(p.is_symlink() for p in alvos)


def monta(raiz, destino):
    claims = pacotes_da_raiz(raiz)
    for nome in dependencias(claims):
        if not re.fullmatch(NOME_RE, nome):
            raise ValueError(f"nome de dependencia invalido: {nome!r}")
        if nome not in claims:
            raise ValueError(f"dependencia {nome!r} nao tem pacotes/{nome}/ofs.claim")
        pasta = raiz / "pacotes" / nome
        main = claims[nome][""].get("main")
        if not main or not caminho_seguro(main) or not (pasta / main).is_file():
            raise ValueError(f"{nome}: main {main!r} ausente em pacotes/{nome}")
        if _tem_link(pasta):
            raise ValueError(f"{nome}: pacotes/{nome} tem link simbolico; recusado")
        alvo = destino / nome
        shutil.rmtree(alvo, ignore_errors=True)  # sem resto de versao anterior
        alvo.mkdir(parents=True, exist_ok=True)
        shutil.copytree(pasta / "lib", alvo / "lib")
        for arq in ("ofs.claim", "LICENSE"):
            shutil.copy2(pasta / arq, alvo / arq)
        # attach {nome_com_underscore} procura nome_com_underscore.ofs (hifen vira underscore no attach)
        (destino / f"{nome.replace('-', '_')}.ofs").write_text(
            f"attach {{F:{nome}/{main}}}\n", encoding="utf-8"
        )
    return dependencias(claims)


def main(argv):
    raiz = Path(argv[0]).resolve() if len(argv) > 0 else RAIZ_PADRAO
    destino = Path(argv[1]).expanduser().resolve() if len(argv) > 1 else Path.home() / ".ofs" / "libs"
    try:
        nomes = monta(raiz, destino)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        print(f"monta_libs: {erro}", file=sys.stderr)
        return 1
    print(f"monta_libs: {len(nomes)} pacote(s) em {destino}: {', '.join(nomes)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
