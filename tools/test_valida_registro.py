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
