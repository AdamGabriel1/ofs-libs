"""Testes de gera_status sem rede. Rodar: python3 -m pytest tools/test_gera_status.py"""
import json
import sys

import pytest

import gera_status as gs
from conftest import escreve_registro


@pytest.fixture
def raiz(repo_minimo):
    """'publicado' no registro, 'fora' em nao-registrados, 'solta' sem situação."""
    (repo_minimo / "pacotes" / "publicado").mkdir()
    (repo_minimo / "pacotes" / "publicado" / "ofs.claim").write_text(
        "name = publicado\nversion = 0.1.0\nlicense = MIT\n", encoding="utf-8")
    (repo_minimo / "pacotes" / "fora").mkdir()
    (repo_minimo / "pacotes" / "solta").mkdir()
    escreve_registro(repo_minimo, [{
        "name": "publicado",
        "channels": {"latest": "0.1.0", "beta": "0.1.0"},
        "versions": {"0.1.0": {}},
    }])
    (repo_minimo / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "fora", "motivo": "sem licença"}]), encoding="utf-8")
    return repo_minimo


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
    monkeypatch.setattr(gs, "RAIZ", raiz)
    monkeypatch.setattr(sys, "argv", ["gera_status.py", "--checar"])
    alvo = raiz / "catalogo" / "status.json"

    assert gs.main() == 1  # arquivo ausente conta como desatualizado

    alvo.write_text("[]\n", encoding="utf-8")  # commitado mas fora de date
    assert gs.main() == 1

    alvo.write_text(gs.conteudo(raiz), encoding="utf-8")
    assert gs.main() == 0


def test_main_escreve_status(raiz, monkeypatch, capsys):
    monkeypatch.setattr(gs, "RAIZ", raiz)
    monkeypatch.setattr(sys, "argv", ["gera_status.py"])

    assert gs.main() == 0

    escrito = json.loads((raiz / "catalogo" / "status.json").read_text(encoding="utf-8"))
    assert _por_nome(escrito)["publicado"]["situacao"] == "publicado"
    assert _por_nome(escrito)["fora"]["situacao"] == "fora do registro"
    assert "escrito catalogo/status.json" in capsys.readouterr().out


def test_main_checar_imprime_mensagem(raiz, monkeypatch, capsys):
    monkeypatch.setattr(gs, "RAIZ", raiz)
    monkeypatch.setattr(sys, "argv", ["gera_status.py", "--checar"])

    assert gs.main() == 1
    assert "desatualizado" in capsys.readouterr().out


def test_main_recebe_raiz_como_argumento(raiz, tmp_path, monkeypatch, capsys):
    """Raiz passada a main() vence o padrão RAIZ, que aponta para outra pasta vazia."""
    outra = tmp_path / "outra"
    outra.mkdir()
    monkeypatch.setattr(gs, "RAIZ", outra)
    monkeypatch.setattr(sys, "argv", ["gera_status.py"])

    assert gs.main(raiz) == 0

    assert (raiz / "catalogo" / "status.json").is_file()
    assert not (outra / "catalogo" / "status.json").exists()
    assert "escrito catalogo/status.json (3 pasta(s))" in capsys.readouterr().out


def test_main_usa_a_raiz_recebida_nao_a_real(raiz, monkeypatch, capsys):
    """Com RAIZ apontando para tmp, a contagem e o arquivo vêm de tmp, não do repositório real."""
    monkeypatch.setattr(gs, "RAIZ", raiz)
    monkeypatch.setattr(sys, "argv", ["gera_status.py"])

    assert gs.main() == 0

    escrito = json.loads((raiz / "catalogo" / "status.json").read_text(encoding="utf-8"))
    assert sorted(i["name"] for i in escrito) == ["fora", "publicado", "solta"]
    assert "escrito catalogo/status.json (3 pasta(s))" in capsys.readouterr().out


def test_readme_por_categoria(raiz, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["gera_status.py"])
    (raiz / "README.md").write_text(f"antes\n{gs.INICIO}\nvelho\n{gs.FIM}\ndepois\n", encoding="utf-8")
    cat = raiz / "catalogo" / "categorias.json"
    nomes = ["fora", "publicado", "solta"]
    cat.write_text(json.dumps([{"nome": {"pt-BR": "Web"}, "pacotes": nomes}]), encoding="utf-8")
    assert gs.main(raiz) == 0
    texto = (raiz / "README.md").read_text(encoding="utf-8")
    assert texto.startswith("antes\n") and texto.endswith("depois\n") and "velho" not in texto
    assert "### Web" in texto and "[`publicado`](pacotes/publicado/)" in texto
    monkeypatch.setattr(sys, "argv", ["gera_status.py", "--checar"])
    assert gs.main(raiz) == 0
    for errado in (nomes[:2], nomes + ["fora"], nomes + ["inexistente"]):
        cat.write_text(json.dumps([{"nome": {"pt-BR": "Web"}, "pacotes": errado}]), encoding="utf-8")
        assert gs.main(raiz) == 1
