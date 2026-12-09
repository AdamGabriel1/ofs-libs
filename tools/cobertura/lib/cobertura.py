"""Cobertura de linhas para programas OFS.

Uso: python3 cobertura.py <programa.ofs | pasta_de_testes> [--raiz DIR] [--ofs BIN]

shortcut: o ofs 3.0.11 nao expoe hook de execucao por linha (run/ir/ast/fossil nao
dao rastro). Por isso instrumentamos uma copia temporaria: antes de cada linha
executavel dos modulos medidos entra `cob_hit("arquivo:linha")`, que imprime um
marcador no stdout. Limites: linha com varios comandos conta como uma; um
`if (...)` sem chaves seguido de corpo na linha seguinte nao e medido; blocos
`monolith` sao ignorados pela palavra-chave. Subir para rastreio nativo do
runtime quando o ofs expuser um hook de execucao por linha.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

MARCA = "@@COB "
TIMEOUT_S = 60
HELPER_SRC = (
    'vein cob_hit(id: obsidian) -> void {\n'
    '    echo("@@COB " + id);\n'
    '}\n'
)
_TEXTO = re.compile(r'"(?:\\.|[^"\\])*"')
_CONTROLE = re.compile(r"(if|else|while|for)\b.*\)$")


def _limpa(linha):
    """Remove strings e comentarios de linha para contar chaves com seguranca."""
    linha = _TEXTO.sub('""', linha)
    i = linha.find("//")
    return linha[:i] if i >= 0 else linha


def linhas_executaveis(texto):
    """Conjunto de numeros (1-based) das linhas que iniciam um comando dentro de funcao."""
    exec_ = set()
    prof = 0
    base_tipo = None  # profundidade de um bloco `monolith` em curso
    prev = ""  # ultimo trecho nao vazio, sem comentario
    for n, bruta in enumerate(texto.splitlines(), 1):
        codigo = _limpa(bruta).strip()
        if not codigo:
            continue
        if base_tipo is None and prof == 0 and re.match(r"monolith\b", codigo):
            base_tipo = 0
        comando = (
            base_tipo is None
            and prof >= 1
            and codigo not in ("{", "}")
            and not codigo.startswith(("}", "else"))
            and (
                prev.endswith((";", "{", "}"))
                or _CONTROLE.match(prev) is not None
            )
        )
        if comando:
            exec_.add(n)
        prof += codigo.count("{") - codigo.count("}")
        if base_tipo is not None and prof <= base_tipo:
            base_tipo = None
        prev = codigo
    return exec_


def instrumenta(texto, rel, caminho_helper_rel):
    """Devolve o fonte com `attach` do helper no topo e `cob_hit` antes de cada comando."""
    exec_ = linhas_executaveis(texto)
    saida = ['attach {F:%s}' % caminho_helper_rel]
    for n, linha in enumerate(texto.split("\n"), 1):
        if n in exec_:
            indent = linha[: len(linha) - len(linha.lstrip())]
            saida.append('%scob_hit("%s:%d");' % (indent, rel, n))
        saida.append(linha)
    return "\n".join(saida)


def _raiz_padrao(alvo):
    base = alvo if os.path.isdir(alvo) else os.path.dirname(os.path.abspath(alvo))
    base = os.path.abspath(base)
    return os.path.dirname(base) if os.path.basename(base) == "tests" else base


def _medidos(raiz):
    """Todos os .ofs sob a raiz, exceto pastas `tests`."""
    achados = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d not in ("tests", ".git", "__pycache__")]
        for nome in filenames:
            if nome.endswith(".ofs"):
                achados.append(os.path.relpath(os.path.join(dirpath, nome), raiz).replace(os.sep, "/"))
    return sorted(achados)


def _programas(alvo):
    if os.path.isdir(alvo):
        return sorted(
            os.path.join(alvo, n) for n in os.listdir(alvo) if n.endswith(".ofs")
        )
    return [alvo]


def cobre(alvo, raiz=None, ofs_bin="ofs"):
    """Roda os programas de `alvo` numa copia instrumentada.

    Devolve (relatorio, saida, codigo) onde relatorio e {rel: (executaveis, tocadas)}.
    """
    alvo = os.path.abspath(alvo)
    raiz = os.path.abspath(raiz) if raiz else _raiz_padrao(alvo)
    progs = _programas(alvo)
    if not progs:
        raise SystemExit("cobertura: nenhum .ofs em %s" % alvo)

    tmp = tempfile.mkdtemp(prefix="cobertura-")
    try:
        helper = os.path.join(tmp, "cob", "cob.ofs")
        os.makedirs(os.path.dirname(helper))
        with open(helper, "w", encoding="utf-8") as f:
            f.write(HELPER_SRC)

        copia = os.path.join(tmp, "src")
        shutil.copytree(raiz, copia, ignore=shutil.ignore_patterns(".git", "__pycache__"))

        medidos = _medidos(raiz)
        executaveis = {}
        for rel in medidos:
            destino = os.path.join(copia, rel)
            with open(destino, encoding="utf-8") as f:
                original = f.read()
            executaveis[rel] = linhas_executaveis(original)
            rel_helper = os.path.relpath(helper, os.path.dirname(destino)).replace(os.sep, "/")
            with open(destino, "w", encoding="utf-8") as f:
                f.write(instrumenta(original, rel, rel_helper))

        # Os programas de teste ficam na copia, mas sem instrumentacao.
        tocadas = set()
        saida_total = []
        codigo = 0
        for prog in progs:
            rel_prog = os.path.relpath(prog, raiz)
            copia_prog = os.path.join(copia, rel_prog)
            try:
                r = subprocess.run(
                    [ofs_bin, "run", copia_prog],
                    cwd=os.path.dirname(copia_prog),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=TIMEOUT_S,
                )
            except subprocess.TimeoutExpired:
                saida_total.append("cobertura: tempo esgotado em %s" % rel_prog)
                codigo = 1
                continue
            for linha in r.stdout.splitlines():
                if linha.startswith(MARCA):
                    tocadas.add(linha[len(MARCA):].strip())
                else:
                    saida_total.append(linha)
            if r.stderr:
                saida_total.append(r.stderr.rstrip("\n"))
            if r.returncode != 0:
                saida_total.append("cobertura: %s terminou com codigo %d" % (rel_prog, r.returncode))
                codigo = r.returncode

        relatorio = {}
        for rel in medidos:
            exec_ = executaveis[rel]
            hit = {n for n in exec_ if "%s:%d" % (rel, n) in tocadas}
            relatorio[rel] = (sorted(exec_), sorted(hit))
        return relatorio, "\n".join(saida_total), codigo
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def formata(relatorio):
    linhas = []
    tot_e = tot_t = 0
    for rel, (exec_, hit) in relatorio.items():
        e, t = len(exec_), len(hit)
        tot_e += e
        tot_t += t
        pct = 100.0 * t / e if e else 100.0
        tocou = set(hit)
        nao = [str(n) for n in exec_ if n not in tocou]
        linha = "%s: %d/%d linhas (%.1f%%)" % (rel, t, e, pct)
        if nao:
            linha += " | nao tocadas: " + ", ".join(nao)
        linhas.append(linha)
    pct_tot = 100.0 * tot_t / tot_e if tot_e else 100.0
    linhas.append("TOTAL: %d/%d linhas (%.1f%%)" % (tot_t, tot_e, pct_tot))
    return "\n".join(linhas)


def main(argv=None):
    p = argparse.ArgumentParser(description="Cobertura de linhas para programas OFS.")
    p.add_argument("alvo", help="programa .ofs ou pasta com testes .ofs")
    p.add_argument("--raiz", help="pasta do pacote a medir (padrao: pai de 'tests')")
    p.add_argument("--ofs", default=os.environ.get("OFS_BIN", "ofs"), help="binario do ofs")
    a = p.parse_args(argv)
    relatorio, saida, codigo = cobre(a.alvo, a.raiz, a.ofs)
    if saida:
        print(saida)
    print(formata(relatorio))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
