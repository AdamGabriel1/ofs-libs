"""Testes do verificador de pacotes. Rodar: python3 -m pytest tools/test_verifica_pacotes.py"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))

import verifica_pacotes as vp  # noqa: E402

CLAIM = "name = {n}\nversion = 0.1.0\nmain = lib/{n}.ofs\nlicense = Apache-2.0\n"


def _monta(tmp_path, pacotes_registro):
    (tmp_path / "pacotes").mkdir()
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text("[]", encoding="utf-8")
    reg = {"version": "2", "packages": [
        {"name": n, "license": "Apache-2.0", "channels": {"latest": "0.1.0", "beta": "0.1.0"}}
        for n in pacotes_registro]}
    (tmp_path / "registry.json").write_text(json.dumps(reg), encoding="utf-8")
    return tmp_path


def _pacote_valido(tmp_path, nome):
    pasta = tmp_path / "pacotes" / nome
    (pasta / "tests").mkdir(parents=True)
    (pasta / "ofs.claim").write_text(CLAIM.format(n=nome), encoding="utf-8")
    (pasta / "README.md").write_text("# " + nome, encoding="utf-8")


def _situacoes(linhas):
    return {n: s for n, s, _ in linhas}


def test_pacote_valido_e_quebrado(tmp_path):
    _monta(tmp_path, ["bom", "quebrado"])
    _pacote_valido(tmp_path, "bom")
    quebrado = tmp_path / "pacotes" / "quebrado"
    quebrado.mkdir()  # sem ofs.claim, sem README, sem tests/
    linhas = vp.verifica(tmp_path)
    sit = _situacoes(linhas)
    assert sit["bom"] == "ok"
    assert sit["quebrado"] == "erro"
    msgs = dict((n, m) for n, _, m in linhas)["quebrado"]
    assert any("ofs.claim" in m for m in msgs)
    assert any("README" in m for m in msgs)


def test_sem_tests_e_aviso(tmp_path):
    _monta(tmp_path, ["sem_testes"])
    _pacote_valido(tmp_path, "sem_testes")
    (tmp_path / "pacotes" / "sem_testes" / "tests").rmdir()
    assert _situacoes(vp.verifica(tmp_path))["sem_testes"] == "aviso"


def test_nome_divergente_do_registro_e_erro(tmp_path):
    _monta(tmp_path, ["x"])
    _pacote_valido(tmp_path, "x")
    (tmp_path / "pacotes" / "x" / "ofs.claim").write_text(CLAIM.format(n="x").replace("Apache-2.0", "MIT"),
                                                          encoding="utf-8")
    assert _situacoes(vp.verifica(tmp_path))["x"] == "erro"


def test_declarado_sem_pasta_e_erro(tmp_path):
    _monta(tmp_path, ["fantasma"])
    assert ("fantasma", "erro") in [(n, s) for n, s, _ in vp.verifica(tmp_path)]


def test_registro_real_roda():
    # Smoke: o verificador percorre o repositório real sem exceção.
    assert len(vp.verifica(RAIZ)) >= 1
