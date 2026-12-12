"""Testes da assinatura do registro e da regressão de latest. Sem rede. Rodar: python3 -m pytest tools/"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

import verifica_registro_assinado as v
from conftest import assinantes_com, escreve_registro

RAIZ = Path(__file__).resolve().parent.parent


def _assina(chave: Path, reg: Path):
    Path(str(reg) + ".sig").unlink(missing_ok=True)  # ssh-keygen recusa sobrescrever sem tty
    subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(chave), "-n", v.NAMESPACE, str(reg)],
                   check=True, capture_output=True)


def _reg(tmp: Path, latest: str, nome: str = "registry.json") -> Path:
    r = tmp / nome
    r.write_text(json.dumps({"version": "2", "packages": [
        {"name": "x", "channels": {"latest": latest, "beta": latest}, "versions": {}}]}), encoding="utf-8")
    return r


def test_assinatura_valida_passa(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    signers = assinantes_com(tmp_path / "allowed_signers", k)
    reg = _reg(tmp_path, "0.2.0")
    _assina(k, reg)
    assert v.main(["--registro", str(reg), "--assinantes", str(signers)]) == 0
    assert capsys.readouterr().out.startswith("OK registry.json assinado")


def test_assinatura_valida_com_assinantes_externos_passa(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    externos = tmp_path / "base"
    externos.mkdir()
    signers = assinantes_com(externos / "allowed_signers", k)
    reg = _reg(tmp_path, "0.2.0")
    _assina(k, reg)
    assert v.main(["--registro", str(reg), "--assinantes", str(signers)]) == 0
    assert capsys.readouterr().out.startswith("OK registry.json assinado")


def test_assinatura_de_chave_fora_dos_assinantes_externos_falha(tmp_path, chave_ssh, capsys):
    atacante = chave_ssh("atacante")
    confiavel = chave_ssh("confiavel")
    signers = assinantes_com(tmp_path / "allowed_signers", confiavel)
    reg = _reg(tmp_path, "0.2.0")
    _assina(atacante, reg)  # PR troca a chave e reassina; a base não confia nela
    assert v.main(["--registro", str(reg), "--assinantes", str(signers)]) == 1
    assert "assinatura de registry.json inválida ou ausente" in capsys.readouterr().out


def test_registro_alterado_depois_de_assinado_falha(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    signers = assinantes_com(tmp_path / "allowed_signers", k)
    reg = _reg(tmp_path, "0.2.0")
    _assina(k, reg)
    reg.write_text(reg.read_text().replace("0.2.0", "0.9.9"), encoding="utf-8")
    assert v.main(["--registro", str(reg), "--assinantes", str(signers)]) == 1
    assert "assinatura de registry.json inválida ou ausente" in capsys.readouterr().out


def test_sem_assinatura_falha(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    signers = assinantes_com(tmp_path / "allowed_signers", k)
    reg = _reg(tmp_path, "0.2.0")
    assert v.main(["--registro", str(reg), "--assinantes", str(signers)]) == 1
    assert "ERRO assinatura" in capsys.readouterr().out


def test_base_com_regressao_falha_e_nomeia_o_pacote(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    signers = assinantes_com(tmp_path / "allowed_signers", k)
    reg = _reg(tmp_path, "0.1.0")
    _assina(k, reg)
    base = _reg(tmp_path, "0.2.0", nome="base.json")
    rc = v.main(["--registro", str(reg), "--assinantes", str(signers), "--base", str(base)])
    assert rc == 1
    assert "x: canal latest regrediu de 0.2.0 para 0.1.0" in capsys.readouterr().out


def test_base_sem_regressao_passa(tmp_path, chave_ssh, capsys):
    k = chave_ssh("k")
    signers = assinantes_com(tmp_path / "allowed_signers", k)
    reg = _reg(tmp_path, "0.3.0")
    _assina(k, reg)
    base = _reg(tmp_path, "0.2.0", nome="base.json")
    rc = v.main(["--registro", str(reg), "--assinantes", str(signers), "--base", str(base)])
    assert rc == 0
    assert "sem regressão de latest" in capsys.readouterr().out


def test_regressao_de_latest_e_pega(tmp_path):
    atual = {"packages": [{"name": "x", "channels": {"latest": "0.1.0"}}]}
    base = {"packages": [{"name": "x", "channels": {"latest": "0.2.0"}}]}
    assert v.regressoes(atual, base)


def test_avanco_de_latest_passa(tmp_path):
    atual = {"packages": [{"name": "x", "channels": {"latest": "0.10.0"}}]}
    base = {"packages": [{"name": "x", "channels": {"latest": "0.9.0"}}]}
    assert v.regressoes(atual, base) == []


@pytest.mark.repo_real
def test_registro_real_com_assinatura_e_sem_regressao(capsys):
    assert v.main([]) == 0
    assert capsys.readouterr().out.startswith("OK registry.json assinado")
