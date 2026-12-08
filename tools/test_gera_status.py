"""Testes de gera_status sem rede. Rodar: python3 -m pytest tools/test_gera_status.py"""
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))

import gera_status as gs  # noqa: E402


@pytest.fixture
def raiz(tmp_path):
    """Repo mínimo: 'publicado' no registro, 'fora' em nao-registrados, 'solta' sem situação."""
    (tmp_path / "pacotes" / "publicado").mkdir(parents=True)
    (tmp_path / "pacotes" / "publicado" / "ofs.claim").write_text(
        "name = publicado\nversion = 0.1.0\nlicense = MIT\n", encoding="utf-8")
    (tmp_path / "pacotes" / "fora").mkdir()
    (tmp_path / "pacotes" / "solta").mkdir()
    (tmp_path / "registry.json").write_text(json.dumps({"version": "2", "packages": [{
        "name": "publicado",
        "channels": {"latest": "0.1.0", "beta": "0.1.0"},
        "versions": {"0.1.0": {}},
    }]}), encoding="utf-8")
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "fora", "motivo": "sem licença"}]), encoding="utf-8")
    return tmp_path


def _por_nome(itens):
    return {i["name"]: i for i in itens}


def test_situacoes(raiz):
    itens = _por_nome(gs.gera(raiz))
    assert itens["publicado"]["situacao"] == "publicado"
    assert itens["publicado"]["canal_latest"] == "0.1.0"
    assert itens["publicado"]["versoes_publicadas"] == ["0.1.0"]
    assert itens["publicado"]["licenca"] == "MIT"
    assert itens["fora"]["situacao"] == "fora do registro"
    assert itens["fora"]["motivo"] == "sem licença"
    assert itens["solta"]["situacao"] == "sem situação"


def test_checar_detecta_divergencia(raiz, monkeypatch):
    original = gs.conteudo
    monkeypatch.setattr(gs, "RAIZ", raiz)
    monkeypatch.setattr(gs, "conteudo", lambda: original(raiz))
    monkeypatch.setattr(sys, "argv", ["gera_status.py", "--checar"])
    alvo = raiz / "catalogo" / "status.json"

    assert gs.main() == 1  # arquivo ausente conta como desatualizado

    alvo.write_text("[]\n", encoding="utf-8")  # commitado mas fora de date
    assert gs.main() == 1

    alvo.write_text(original(raiz), encoding="utf-8")
    assert gs.main() == 0
