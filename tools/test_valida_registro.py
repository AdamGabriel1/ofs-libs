"""Testes do validador do registro. Rodar: python3 -m pytest tools/test_valida_registro.py"""
import copy
import json
from pathlib import Path

import pytest

import valida_registro as v
from conftest import escreve_registro

RAIZ = Path(__file__).resolve().parent.parent
REG = json.loads((RAIZ / "registry.json").read_text(encoding="utf-8"))


def _erros(reg):
    return v.valida(reg, RAIZ)


@pytest.mark.repo_real
def test_registro_real_passa():
    assert _erros(REG) == []


@pytest.mark.repo_real
def test_main_registro_real_imprime_ok(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["valida_registro.py", str(RAIZ / "registry.json")])
    assert v.main() == 0
    assert capsys.readouterr().out.startswith("OK ")


def test_main_registro_invalido_sai_com_1(tmp_path, monkeypatch, capsys):
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["sha256"] = "curto"
    arq = tmp_path / "registry.json"
    arq.write_text(json.dumps(reg), encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["valida_registro.py", str(arq)])
    assert v.main() == 1
    assert "ERRO" in capsys.readouterr().out


def test_main_arquivo_ilegivel_sai_com_1(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["valida_registro.py", str(tmp_path / "nao_existe.json")])
    assert v.main() == 1
    assert "ERRO ao ler" in capsys.readouterr().out


def test_url_sem_https_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["url"] = "http://exemplo.invalid/p.tar.gz"
    assert any("url deve começar com https://" in e for e in _erros(reg))


def test_sha256_malformado_e_pego():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["sha256"] = "A" * 63  # 63 caracteres e maiúsculas
    assert any("sha256 inválido" in e for e in _erros(reg))


def test_main_divergente_do_claim_e_pego():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["main"] = "lib/nao_existe.ofs"
    assert any("main" in e for e in _erros(reg))


def test_dependencia_inexistente_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["deps"] = {"fantasma": "^1.0.0"}
    assert any("fantasma" in e for e in _erros(reg))


def test_deps_ausentes_no_registro_sao_pegas():
    reg = copy.deepcopy(REG)
    alvo = next(p for p in reg["packages"] if p["name"] not in v.pendentes() and p["versions"][p["channels"]["latest"]].get("deps"))
    del alvo["versions"][alvo["channels"]["latest"]]["deps"]
    assert any("deps do registro diferem" in e for e in _erros(reg))


def test_licenca_divergente_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["license"] = "MIT"
    assert any("license" in e for e in _erros(reg))


def test_fora_do_registro_com_nome_registrado_e_pego(repo_minimo):
    escreve_registro(repo_minimo, REG["packages"])
    (repo_minimo / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "regex", "motivo": "x"}]), encoding="utf-8")
    erros = v.valida_fora_do_registro(repo_minimo)
    assert any("já está no registro" in e for e in erros)


def test_pasta_sem_claim_e_pega(repo_minimo):
    (repo_minimo / "pacotes" / "solta").mkdir()
    (repo_minimo / "catalogo" / "nao-registrados.json").write_text(
        json.dumps([{"name": "solta", "motivo": "teste"}]), encoding="utf-8")
    erros = v.valida_pastas(repo_minimo)
    assert any("sem ofs.claim" in e for e in erros)


def test_pasta_fora_do_registro_e_pega(repo_minimo):
    (repo_minimo / "pacotes" / "perdida").mkdir()
    (repo_minimo / "pacotes" / "perdida" / "ofs.claim").write_text("name = perdida\n", encoding="utf-8")
    assert any("perdida" in e for e in v.valida_pastas(repo_minimo))


@pytest.mark.repo_real
def test_registro_real_tem_todas_as_pastas():
    assert v.valida_pastas(RAIZ) == []


def test_dependencia_sem_versao_compativel_e_pega():
    reg = copy.deepcopy(REG)
    reg["packages"][0]["versions"]["0.1.0"]["deps"] = {"ofsweb": "^99.0.0"}
    assert any("sem versão compatível" in e for e in _erros(reg))


def test_faixa_caret_segue_semver_para_0_x():
    assert v.compativel("^0.1.0", "0.1.5")
    assert not v.compativel("^0.1.0", "0.2.0")  # 0.x: minor muda o significado
    assert not v.compativel("^0.1.5", "0.1.0")  # abaixo do mínimo
    assert v.compativel("^1.2.0", "1.9.0")
    assert not v.compativel("^1.2.0", "2.0.0")
    assert v.compativel("^0.0.3", "0.0.3") and not v.compativel("^0.0.3", "0.0.4")


def test_ciclo_de_dependencia_e_pego():
    reg = {"version": "2", "packages": [
        {"name": "a", "versions": {"1.0.0": {"deps": {"b": "^1.0.0"}}}},
        {"name": "b", "versions": {"1.0.0": {"deps": {"a": "^1.0.0"}}}},
    ]}
    erros = v.ciclos(reg)
    assert len(erros) == 1 and "a -> b -> a" in erros[0]
    assert any("ciclo" in e for e in _erros(reg))


@pytest.mark.repo_real
def test_sem_ciclo_no_registro_real():
    assert v.ciclos(REG) == []


def test_versao_do_claim_ausente_do_registro_e_pega():
    reg = copy.deepcopy(REG)
    p = next(p for p in reg["packages"] if p["name"] not in v.pendentes())
    p["versions"] = {"9.9.9": dict(p["versions"][p["channels"]["latest"]])}
    p["channels"] = {"latest": "9.9.9", "beta": "9.9.9"}
    assert any("ofs.claim" in e and "ausente" in e for e in _erros(reg))


def test_main_valida_a_raiz_recebida_nao_a_real(repo_minimo, monkeypatch, capsys):
    """Pasta órfã só existe no repo temporário: main() precisa acusá-la, não olhar pacotes/ real."""
    (repo_minimo / "pacotes" / "orfa").mkdir()
    arq = repo_minimo / "registry.json"
    monkeypatch.setattr("sys.argv", ["valida_registro.py", str(arq)])
    assert v.main() == 1
    assert "pacotes/orfa sem ofs.claim" in capsys.readouterr().out


def test_main_repo_temporario_limpo_sai_com_0(repo_minimo, monkeypatch, capsys):
    # Registro vazio e pacotes/ vazio no tmp: nada do repositório real deve aparecer.
    monkeypatch.setattr("sys.argv", ["valida_registro.py", str(repo_minimo / "registry.json")])
    assert v.main() == 0
    assert capsys.readouterr().out.startswith("OK 0 pacote(s)")


def test_valida_pastas_e_fora_usam_raiz_passada(repo_minimo):
    (repo_minimo / "pacotes" / "solta").mkdir()
    assert any("solta" in e for e in v.valida_pastas(repo_minimo))
    assert v.valida_fora_do_registro(repo_minimo) == []


def test_versao_pendente_so_passa_se_declarada_maior_e_igual_ao_claim(repo_minimo):
    regex = next(p for p in REG["packages"] if p["name"] == "regex")
    escreve_registro(repo_minimo, [regex])
    pasta = repo_minimo / "pacotes" / "regex"
    pasta.mkdir()
    (pasta / "ofs.claim").write_text("version = 9.0.0\n", encoding="utf-8")
    arq = repo_minimo / "catalogo" / "versoes-pendentes.json"

    def erros(versao):
        arq.write_text(json.dumps([{"name": "regex", "versao": versao, "motivo": "x"}]), encoding="utf-8")
        return v.valida_pendentes(repo_minimo)

    assert erros("9.0.0") == []
    assert any("difere do ofs.claim" in e for e in erros("9.0.1"))
    assert any("já está no registro" in e for e in erros(regex["channels"]["latest"]))
    (pasta / "ofs.claim").write_text("version = 0.0.1\n", encoding="utf-8")
    assert any("não é maior" in e for e in erros("0.0.1"))
