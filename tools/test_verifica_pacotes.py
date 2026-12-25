"""Testes do verificador de pacotes. Rodar: python3 -m pytest tools/test_verifica_pacotes.py"""
import json
import sys
from pathlib import Path

import pytest

import verifica_pacotes as vp
from conftest import escreve_registro

RAIZ = Path(__file__).resolve().parent.parent
CLAIM = "name = {n}\nversion = 0.1.0\nmain = lib/{n}.ofs\nlicense = Apache-2.0\n"


def _monta(raiz, pacotes_registro):
    reg = [{"name": n, "license": "Apache-2.0", "channels": {"latest": "0.1.0", "beta": "0.1.0"}}
           for n in pacotes_registro]
    escreve_registro(raiz, reg)
    return raiz


def _pacote_valido(raiz, nome):
    pasta = raiz / "pacotes" / nome
    (pasta / "tests").mkdir(parents=True)
    (pasta / "ofs.claim").write_text(CLAIM.format(n=nome), encoding="utf-8")
    (pasta / "README.md").write_text("# " + nome, encoding="utf-8")
    (pasta / "LICENSE").write_text("Apache-2.0", encoding="utf-8")


def _situacoes(linhas):
    return {n: s for n, s, _ in linhas}


def _roda_main(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["verifica_pacotes.py", *map(str, args)])
    return vp.main()


def test_pacote_valido_e_quebrado(repo_minimo):
    _monta(repo_minimo, ["bom", "quebrado"])
    _pacote_valido(repo_minimo, "bom")
    quebrado = repo_minimo / "pacotes" / "quebrado"
    quebrado.mkdir()  # sem ofs.claim, sem README, sem tests/
    linhas = vp.verifica(repo_minimo)
    sit = _situacoes(linhas)
    assert sit["bom"] == "ok"
    assert sit["quebrado"] == "erro"
    msgs = dict((n, m) for n, _, m in linhas)["quebrado"]
    assert any("ofs.claim" in m for m in msgs)
    assert any("README" in m for m in msgs)


def test_sem_tests_e_aviso(repo_minimo):
    _monta(repo_minimo, ["sem_testes"])
    _pacote_valido(repo_minimo, "sem_testes")
    (repo_minimo / "pacotes" / "sem_testes" / "tests").rmdir()
    assert _situacoes(vp.verifica(repo_minimo))["sem_testes"] == "aviso"


def test_nome_divergente_do_registro_e_erro(repo_minimo):
    _monta(repo_minimo, ["x"])
    _pacote_valido(repo_minimo, "x")
    (repo_minimo / "pacotes" / "x" / "ofs.claim").write_text(
        CLAIM.format(n="x").replace("Apache-2.0", "MIT"), encoding="utf-8")
    assert _situacoes(vp.verifica(repo_minimo))["x"] == "erro"


def test_declarado_sem_pasta_e_erro(repo_minimo):
    _monta(repo_minimo, ["fantasma"])
    assert ("fantasma", "erro") in [(n, s) for n, s, _ in vp.verifica(repo_minimo)]


def test_main_imprime_tabela_e_sai_com_1_se_houver_erro(repo_minimo, monkeypatch, capsys):
    _monta(repo_minimo, ["bom", "quebrado"])
    _pacote_valido(repo_minimo, "bom")
    (repo_minimo / "pacotes" / "quebrado").mkdir()
    assert _roda_main(monkeypatch, repo_minimo) == 1
    out = capsys.readouterr().out
    assert out.splitlines()[0].split() == ["pacote", "situacao", "detalhes"]
    assert "quebrado" in out and "falta ofs.claim" in out
    assert "Total: 1 ok, 0 aviso(s), 1 erro(s)" in out


def test_main_sem_erro_sai_com_0(repo_minimo, monkeypatch, capsys):
    _monta(repo_minimo, ["bom"])
    _pacote_valido(repo_minimo, "bom")
    assert _roda_main(monkeypatch, repo_minimo) == 0
    assert "Total: 1 ok, 0 aviso(s), 0 erro(s)" in capsys.readouterr().out


def test_main_registro_ausente_sai_com_1(repo_minimo, monkeypatch, capsys):
    (repo_minimo / "registry.json").unlink()
    assert _roda_main(monkeypatch, repo_minimo) == 1
    assert "ERRO ao verificar" in capsys.readouterr().out


@pytest.mark.repo_real
def test_registro_real_lista_cada_pasta():
    # Cada pasta de pacotes/ aparece na saída; o verificador não pode pular pacote silenciosamente.
    nomes = {n for n, _, _ in vp.verifica(RAIZ)}
    pastas = {d.name for d in (RAIZ / "pacotes").iterdir() if d.is_dir() and not d.name.startswith(".")}
    assert pastas <= nomes
    assert all(s in ("ok", "aviso", "erro") for _, s, _ in vp.verifica(RAIZ))


def test_dependencia_usada_sem_declarar(repo_minimo):
    _monta(repo_minimo, ["base", "usa"])
    for nome in ("base", "usa"):
        _pacote_valido(repo_minimo, nome)
    lib = repo_minimo / "pacotes" / "usa" / "lib"
    lib.mkdir()
    (lib / "usa.ofs").write_text("attach {net}\nattach {F:../../base/lib/base.ofs}\n", encoding="utf-8")
    msgs = dict((n, m) for n, _, m in vp.verifica(repo_minimo))["usa"]
    assert msgs == ["usa base, mas não o declara em [deps]"]
    with open(lib.parent / "ofs.claim", "a", encoding="utf-8") as f:
        f.write("\n[deps]\nbase = ^0.1.0\n")
    assert _situacoes(vp.verifica(repo_minimo))["usa"] == "ok"
    claim = lib.parent / "ofs.claim"
    claim.write_text(claim.read_text(encoding="utf-8").replace("^0.1.0", "^0.2.0"), encoding="utf-8")
    assert dict((n, m) for n, _, m in vp.verifica(repo_minimo))["usa"] == ["pede base ^0.2.0, mas o repositório está em 0.1.0"]
