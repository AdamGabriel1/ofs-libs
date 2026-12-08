"""Testes do validador do registro. Rodar: python3 -m pytest tools/test_valida_registro.py"""
import copy
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))

import valida_registro as v  # noqa: E402

REG = json.loads((RAIZ / "registry.json").read_text(encoding="utf-8"))


def _erros(reg):
    return v.valida(reg, RAIZ)


def test_registro_real_passa():
    assert _erros(REG) == []


def test_main_divergente_do_claim_e_pego():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["main"] = "lib/nao_existe.ofs"
    assert any("main" in e for e in _erros(reg))


def test_dependencia_inexistente_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["deps"] = {"fantasma": "^1.0.0"}
    assert any("fantasma" in e for e in _erros(reg))


def test_licenca_divergente_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["license"] = "MIT"
    assert any("license" in e for e in _erros(reg))


def test_fora_do_registro_com_nome_registrado_e_pego(tmp_path):
    (tmp_path / "registry.json").write_text(json.dumps(REG), encoding="utf-8")
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "regex", "motivo": "x"}]), encoding="utf-8")
    (tmp_path / "pacotes").mkdir()
    erros = v.valida_fora_do_registro(tmp_path)
    assert any("já está no registro" in e for e in erros)


def test_pasta_sem_claim_e_pega(tmp_path):
    (tmp_path / "pacotes" / "solta").mkdir(parents=True)
    (tmp_path / "registry.json").write_text(json.dumps({"version": "2", "packages": []}), encoding="utf-8")
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "solta", "motivo": "teste"}]), encoding="utf-8")
    erros = v.valida_pastas(tmp_path)
    assert any("sem ofs.claim" in e for e in erros)


def test_pasta_fora_do_registro_e_pega(tmp_path):
    (tmp_path / "pacotes" / "perdida").mkdir(parents=True)
    (tmp_path / "pacotes" / "perdida" / "ofs.claim").write_text("name = perdida\n", encoding="utf-8")
    (tmp_path / "registry.json").write_text(json.dumps({"version": "2", "packages": []}), encoding="utf-8")
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text("[]", encoding="utf-8")
    assert any("perdida" in e for e in v.valida_pastas(tmp_path))


def test_registro_real_tem_todas_as_pastas():
    assert v.valida_pastas(RAIZ) == []
