"""Testes de monta_libs.py. Rodar: python3 -m pytest tools/test_monta_libs.py"""
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))

import monta_libs as m  # noqa: E402


def _pacote(raiz, nome, deps=(), main=None):
    pasta = raiz / "pacotes" / nome
    (pasta / "lib").mkdir(parents=True)
    (pasta / "lib" / "x.ofs").write_text("x", encoding="utf-8")
    (pasta / "LICENSE").write_text("MIT", encoding="utf-8")
    main = main or f"lib/{nome}.ofs"
    (pasta / "lib" / f"{nome}.ofs").write_text("y", encoding="utf-8")
    linhas = [f"name = {nome}", "version = 0.1.0", f"main = {main}"]
    if deps:
        linhas += ["[deps]"] + [f"{d} = ^0.1.0" for d in deps]
    (pasta / "ofs.claim").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def test_le_claim_secoes_e_comentarios(tmp_path):
    c = tmp_path / "ofs.claim"
    c.write_text("# c\nname = a\n\n[deps]\nb = ^1.0.0\n", encoding="utf-8")
    assert m.le_claim(c) == {"": {"name": "a"}, "deps": {"b": "^1.0.0"}}


def test_le_claim_linha_invalida(tmp_path):
    c = tmp_path / "ofs.claim"
    c.write_text("solta\n", encoding="utf-8")
    with pytest.raises(ValueError):
        m.le_claim(c)


def test_monta_uniao_de_deps_e_layout(tmp_path):
    raiz, destino = tmp_path / "repo", tmp_path / "libs"
    _pacote(raiz, "base")
    _pacote(raiz, "meio", deps=["base"])
    _pacote(raiz, "topo", deps=["meio"])
    assert m.monta(raiz, destino) == ["base", "meio"]
    assert (destino / "base" / "lib" / "x.ofs").is_file()
    assert (destino / "base" / "ofs.claim").is_file()
    assert (destino / "base" / "LICENSE").is_file()
    assert (destino / "meio.ofs").read_text(encoding="utf-8") == "attach {F:meio/lib/meio.ofs}\n"
    assert not (destino / "topo").exists()


def test_main_dependencia_sem_pacote(tmp_path):
    raiz = tmp_path / "repo"
    _pacote(raiz, "topo", deps=["fantasma"])
    assert m.main([str(raiz), str(tmp_path / "libs")]) == 1


def test_main_main_ausente(tmp_path):
    raiz = tmp_path / "repo"
    _pacote(raiz, "base", main="lib/nao_existe.ofs")
    _pacote(raiz, "topo", deps=["base"])
    assert m.main([str(raiz), str(tmp_path / "libs")]) == 1


def test_main_sucesso(tmp_path):
    raiz = tmp_path / "repo"
    _pacote(raiz, "base")
    _pacote(raiz, "topo", deps=["base"])
    assert m.main([str(raiz), str(tmp_path / "libs")]) == 0
    assert (tmp_path / "libs" / "base.ofs").is_file()


def test_repo_real_lista_as_libs_das_suites():
    # Mesma lista que o job suites montava a mao antes do script.
    assert m.dependencias(m.pacotes_da_raiz(RAIZ)) == ["cli", "codificacao", "hmac", "ini", "lru", "migra", "ofsweb"]
