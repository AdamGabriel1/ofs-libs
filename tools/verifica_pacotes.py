#!/usr/bin/env python3
"""Verifica a consistência de cada pasta em pacotes/ com registry.json.

Uso: python3 tools/verifica_pacotes.py [raiz_do_repositorio]
Sai com 1 se houver erro. Por pacote:
  - registro: pacote declarado em registry.json precisa ter pasta em pacotes/ (erro);
    pasta fora do registro e fora de catalogo/nao-registrados.json (aviso);
  - ofs.claim: existe (erro), tem name/version/main/license (erro) e bate com o registro (erro);
  - README.md e LICENSE existem (erro);
  - tests/ existe (aviso).
Não altera nenhum arquivo de pacote.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from valida_registro import le_claim, pendentes  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CAMPOS_CLAIM = ("name", "version", "main", "license")


def verifica(raiz: Path = RAIZ) -> list[tuple[str, str, list[str]]]:
    """Devolve [(pacote, situacao, mensagens)], situacao em ok|aviso|erro."""
    reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
    no_registro = {p["name"]: p for p in reg.get("packages", [])}
    arq = raiz / "catalogo" / "nao-registrados.json"
    fora = {i.get("name") for i in json.loads(arq.read_text(encoding="utf-8"))} if arq.exists() else set()
    pastas = sorted(d for d in (raiz / "pacotes").iterdir() if d.is_dir() and not d.name.startswith("."))
    nomes = {d.name for d in pastas}
    linhas = []
    esperando = pendentes(raiz)

    for nome in sorted(set(no_registro) - nomes):
        linhas.append((nome, "erro", ["declarado em registry.json, mas pacotes/ não tem a pasta"]))

    for pasta in pastas:
        nome = pasta.name
        erros, avisos = [], []
        if nome not in no_registro and nome not in fora:
            avisos.append("fora do registro e de catalogo/nao-registrados.json")
        claim = pasta / "ofs.claim"
        if not claim.is_file():
            erros.append("falta ofs.claim")
        else:
            try:
                campos = le_claim(claim)[""]
            except ValueError as e:
                erros.append(str(e))
                campos = {}
            for c in CAMPOS_CLAIM:
                if not campos.get(c):
                    erros.append(f"ofs.claim sem o campo '{c}'")
            if campos.get("name") and campos["name"] != nome:
                erros.append(f"ofs.claim name={campos['name']} difere da pasta")
            p = no_registro.get(nome)
            if p:
                for c in ("name", "license"):
                    if campos.get(c) and campos[c] != p.get(c):
                        erros.append(f"{c} do ofs.claim ({campos.get(c)}) difere do registro ({p.get(c)})")
                latest = p.get("channels", {}).get("latest")
                pendente = esperando.get(nome, {}).get("versao") == campos.get("version")
                if latest and campos.get("version") != latest and not pendente:
                    erros.append(f"version do ofs.claim ({campos.get('version')}) difere do canal latest ({latest})")
        if not (pasta / "README.md").is_file():
            erros.append("falta README.md")
        if not (pasta / "LICENSE").is_file():
            erros.append("falta LICENSE")
        if not (pasta / "tests").is_dir():
            avisos.append("sem pasta tests/")
        situacao = "erro" if erros else "aviso" if avisos else "ok"
        linhas.append((nome, situacao, erros + avisos))
    return linhas


def main() -> int:
    raiz = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ
    try:
        linhas = verifica(raiz)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"ERRO ao verificar {raiz}: {e}")
        return 1
    largura = max((len(n) for n, _, _ in linhas), default=7)
    print(f"{'pacote':<{largura}}  situacao  detalhes")
    for nome, situacao, msgs in linhas:
        print(f"{nome:<{largura}}  {situacao:<8}  {'; '.join(msgs)}")
    contagem = {s: sum(1 for _, x, _ in linhas if x == s) for s in ("ok", "aviso", "erro")}
    print(f"\nTotal: {contagem['ok']} ok, {contagem['aviso']} aviso(s), {contagem['erro']} erro(s)")
    return 1 if contagem["erro"] else 0


if __name__ == "__main__":
    sys.exit(main())
