#!/usr/bin/env python3
"""Valida registry.json (formato 2 do Quarry) e o que ele declara sobre cada pacote.

Uso: python3 tools/valida_registro.py [caminho/registry.json]
Sai com 1 se houver erro. Confere:
  - estrutura do registro (campos, canais, sha256 em hex de 64 caracteres, URL https);
  - pacotes/<nome>/ofs.claim existe e bate com o registro (name, version, main, license);
  - o arquivo `main` existe em pacotes/<nome>/;
  - dependências declaradas (versions[v].deps e [deps] do ofs.claim) apontam para pacotes do registro,
    com ao menos uma versão compatível com a faixa (caret semver) e sem ciclos entre pacotes;
  - catalogo/nao-registrados.json: pacotes fora do registro, que existem em pacotes/ e não estão no registro;
  - catalogo/versoes-pendentes.json: versão nova de pacote já registrado, ainda sem release. É a única forma de o
    ofs.claim ficar à frente do canal latest, e vira erro depois que a versão entra no registro.
Não baixa os tarballs nem recalcula o SHA-256 (isso é tools/verifica_releases.py).
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CAMPOS_PACOTE = ("name", "description", "author", "license", "tags", "channels", "versions")
CAMPOS_VERSAO = ("date", "channel", "main", "file", "url", "sha256", "size")
CANAIS = ("beta", "latest")
NOME_RE = r"[a-z0-9][a-z0-9_-]*"  # nome vira nome de pasta: sem barra nem '..'
CARET_RE = r"\^\d+\.\d+\.\d+"


def caminho_seguro(rel: str) -> bool:
    """Caminho relativo à pasta do pacote: não pode ser absoluto nem sair dela com '..'."""
    p = Path(rel)
    return bool(rel) and not p.is_absolute() and ".." not in p.parts


def compativel(faixa: str, ver: str) -> bool:
    """Faixa caret (^X.Y.Z) segundo semver; sem '^', a faixa é uma versão exata."""
    if not faixa.startswith("^"):
        return faixa == ver
    if not re.fullmatch(CARET_RE, faixa):
        return False
    try:
        base = tuple(int(x) for x in faixa[1:].split("."))
        v = tuple(int(x) for x in ver.split("."))
    except ValueError:
        return False
    if v < base:
        return False
    if base[0] > 0:
        return v[0] == base[0]
    if base[1] > 0:
        return v[:2] == base[:2]
    return v == base  # ^0.0.Z só aceita 0.0.Z


def ciclos(reg: dict) -> list[str]:
    """Detecta ciclos entre pacotes do registro, somando as deps de todas as versões."""
    grafo = {p.get("name"): {d for v in p.get("versions", {}).values() for d in (v.get("deps") or {})}
             for p in reg.get("packages", [])}
    erros: list[str] = []
    estado: dict = {}  # 1 = na pilha, 2 = concluído

    def visita(n, pilha):
        estado[n] = 1
        pilha.append(n)
        for m in sorted(grafo.get(n, ())):
            if m not in grafo:
                continue
            if estado.get(m) == 1:
                erros.append("ciclo de dependência: " + " -> ".join(pilha[pilha.index(m):] + [m]))
            elif m not in estado:
                visita(m, pilha)
        pilha.pop()
        estado[n] = 2

    for n in grafo:
        if n not in estado:
            visita(n, [])
    return erros


def le_claim(caminho: Path) -> dict:
    """Lê ofs.claim (chave = valor, seções [nome]). Devolve {secao: {chave: valor}}; a inicial é ''."""
    secoes: dict = {"": {}}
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


def pendentes(raiz: Path = RAIZ) -> dict:
    """{nome: entrada} de catalogo/versoes-pendentes.json."""
    arq = raiz / "catalogo" / "versoes-pendentes.json"
    if not arq.exists():
        return {}
    return {i.get("name", "?"): i for i in json.loads(arq.read_text(encoding="utf-8"))}


def numeros(ver: str) -> tuple:
    return tuple(int(x) for x in str(ver).split("."))


def valida(reg: dict, raiz: Path = RAIZ) -> list[str]:
    erros: list[str] = []
    if reg.get("version") != "2":
        erros.append('version deve ser "2"')
    todos = {q.get("name") for q in reg.get("packages", [])}
    versoes_de = {q.get("name"): list(q.get("versions", {})) for q in reg.get("packages", [])}
    nomes: set[str] = set()
    esperando = pendentes(raiz)
    for p in reg.get("packages", []):
        nome = str(p.get("name", "?"))
        for c in CAMPOS_PACOTE:
            if c not in p:
                erros.append(f"{nome}: falta o campo '{c}'")
        if not re.fullmatch(NOME_RE, nome):
            erros.append(f"nome inválido no registro: {nome!r}")
            continue  # o nome vira caminho em pacotes/: não seguir com ele
        if nome in nomes:
            erros.append(f"{nome}: nome repetido")
        nomes.add(nome)
        versoes = p.get("versions", {})
        pasta = raiz / "pacotes" / nome
        claim = pasta / "ofs.claim"
        campos, deps_claim = {}, {}
        if not claim.is_file():
            erros.append(f"{nome}: falta pacotes/{nome}/ofs.claim")
        else:
            try:
                secoes = le_claim(claim)
            except ValueError as e:
                erros.append(f"{nome}: {e}")
            else:
                campos, deps_claim = secoes[""], secoes.get("deps", {})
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
            if "main" in v:
                if not caminho_seguro(str(v["main"])):
                    erros.append(f"{nome} {ver}: main {v['main']!r} sai da pasta do pacote")
                elif not (pasta / v["main"]).is_file():
                    erros.append(f"{nome} {ver}: main {v['main']} não existe em pacotes/{nome}/")
            if "main" in v and campos and campos.get("main") != v["main"]:
                erros.append(f"{nome} {ver}: main do registro ({v['main']}) difere do ofs.claim ({campos.get('main')})")
            for dep, faixa in (v.get("deps") or {}).items():
                if dep not in todos:
                    erros.append(f"{nome} {ver}: dependência '{dep}' não existe no registro")
                elif not any(compativel(str(faixa), x) for x in versoes_de[dep]):
                    erros.append(f"{nome} {ver}: dependência '{dep}' {faixa} sem versão compatível no registro")
        if campos:
            # ofs.claim traz uma versão só: ela precisa estar entre as versões do registro.
            pendente = esperando.get(nome, {}).get("versao") == campos.get("version")
            if campos.get("version") and campos["version"] not in versoes and not pendente:
                erros.append(f"{nome}: versão {campos['version']} do ofs.claim ausente do registro")
            for chave in ("name", "license"):
                regv = p.get(chave)
                if campos.get(chave) and campos[chave] != regv:
                    erros.append(f"{nome}: {chave} do registro ({regv}) difere do ofs.claim ({campos[chave]})")
            if campos.get("name") and campos["name"] != nome:
                erros.append(f"{nome}: name do ofs.claim é {campos['name']}")
            latest = p.get("channels", {}).get("latest")
            if latest and campos.get("version") and campos["version"] != latest and not pendente:
                erros.append(f"{nome}: ofs.claim está em {campos['version']}, canal latest em {latest}")
        # sem deps na entrada, o Quarry instala o pacote sem as dependencias
        atual = versoes.get(campos.get("version"))
        if atual is not None and (atual.get("deps") or {}) != deps_claim:
            erros.append(f"{nome} {campos['version']}: deps do registro diferem do [deps] do ofs.claim")
        for dep in deps_claim:
            if dep not in todos:
                erros.append(f"{nome}: [deps] '{dep}' não existe no registro")
    return erros + ciclos(reg)


def valida_fora_do_registro(raiz: Path = RAIZ) -> list[str]:
    """Confere catalogo/nao-registrados.json: cada entrada existe em pacotes/ e não está no registro."""
    arq = raiz / "catalogo" / "nao-registrados.json"
    if not arq.exists():
        return []
    reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
    no_registro = {p["name"] for p in reg.get("packages", [])}
    erros = []
    for item in json.loads(arq.read_text(encoding="utf-8")):
        nome = item.get("name", "?")
        if nome in no_registro:
            erros.append(f"fora-do-registro: {nome} já está no registro")
        if not (raiz / "pacotes" / nome).is_dir():
            erros.append(f"fora-do-registro: pacotes/{nome} não existe")
        if not item.get("motivo"):
            erros.append(f"fora-do-registro: {nome} sem 'motivo'")
    return erros


def valida_pendentes(raiz: Path = RAIZ) -> list[str]:
    """Cada versão pendente é de um pacote registrado, é a do ofs.claim e é maior que o canal latest."""
    reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
    no_registro = {p["name"]: p for p in reg.get("packages", [])}
    erros = []
    for nome, item in pendentes(raiz).items():
        ver = str(item.get("versao", ""))
        p = no_registro.get(nome)
        if p is None:
            erros.append(f"versão pendente: {nome} não está no registro")
            continue
        if not item.get("motivo"):
            erros.append(f"versão pendente: {nome} sem 'motivo'")
        claim = raiz / "pacotes" / nome / "ofs.claim"
        if not claim.is_file() or le_claim(claim)[""].get("version") != ver:
            erros.append(f"versão pendente: {nome} {ver} difere do ofs.claim")
        if ver in p.get("versions", {}):
            erros.append(f"versão pendente: {nome} {ver} já está no registro, remova a entrada")
        elif not re.fullmatch(r"\d+\.\d+\.\d+", ver) or numeros(ver) <= numeros(p.get("channels", {}).get("latest", "0.0.0")):
            erros.append(f"versão pendente: {nome} {ver} não é maior que o canal latest")
    return erros


def valida_pastas(raiz: Path = RAIZ) -> list[str]:
    """Toda pasta em pacotes/ tem ofs.claim e está no registro ou em nao-registrados.json."""
    reg = json.loads((raiz / "registry.json").read_text(encoding="utf-8"))
    no_registro = {p["name"] for p in reg.get("packages", [])}
    arq = raiz / "catalogo" / "nao-registrados.json"
    fora = {i.get("name") for i in json.loads(arq.read_text(encoding="utf-8"))} if arq.exists() else set()
    erros = []
    for pasta in sorted((raiz / "pacotes").iterdir()):
        if not pasta.is_dir() or pasta.name.startswith("."):
            continue
        nome = pasta.name
        if not (pasta / "ofs.claim").is_file():
            erros.append(f"pasta: pacotes/{nome} sem ofs.claim")
        if nome not in no_registro and nome not in fora:
            erros.append(f"pasta: pacotes/{nome} não está no registro nem em catalogo/nao-registrados.json")
    return erros


def main() -> int:
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "registry.json"
    try:
        reg = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERRO ao ler {caminho}: {e}")
        return 1
    raiz = caminho.resolve().parent  # pacotes/ e catalogo/ ficam ao lado do registro
    try:
        erros = valida(reg, raiz) + valida_fora_do_registro(raiz) + valida_pastas(raiz) + valida_pendentes(raiz)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"ERRO ao validar {caminho}: {e}")
        return 1
    for e in erros:
        print("ERRO", e)
    if not erros:
        print(f"OK {len(reg.get('packages', []))} pacote(s) em {caminho.name}")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
