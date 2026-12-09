"""Testes da assinatura do registro e da regressão de latest. Sem rede. Rodar: python3 -m pytest tools/"""
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "tools"))

import verifica_registro_assinado as v  # noqa: E402


def _chaves(tmp: Path):
    chave = tmp / "k"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(chave)], check=True)
    pub = (tmp / "k.pub").read_text().split()
    assinantes = tmp / "allowed_signers"
    assinantes.write_text(f"ofs-libs {pub[0]} {pub[1]}\n", encoding="utf-8")
    return chave, assinantes


def _assina(chave: Path, reg: Path):
    sig = Path(str(reg) + ".sig")
    sig.unlink(missing_ok=True)
    subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(chave), "-n", v.NAMESPACE, str(reg)],
                   check=True, capture_output=True)


def _reg(tmp: Path, latest: str) -> Path:
    r = tmp / "registry.json"
    r.write_text(json.dumps({"version": "2", "packages": [
        {"name": "x", "channels": {"latest": latest, "beta": latest}, "versions": {}}]}), encoding="utf-8")
    return r


def test_assinatura_valida_passa(tmp_path):
    chave, assinantes = _chaves(tmp_path)
    reg = _reg(tmp_path, "0.2.0")
    _assina(chave, reg)
    assert v.main(["--registro", str(reg), "--assinantes", str(assinantes)]) == 0


def test_registro_alterado_depois_de_assinado_falha(tmp_path):
    chave, assinantes = _chaves(tmp_path)
    reg = _reg(tmp_path, "0.2.0")
    _assina(chave, reg)
    reg.write_text(reg.read_text().replace("0.2.0", "0.9.9"), encoding="utf-8")
    assert v.main(["--registro", str(reg), "--assinantes", str(assinantes)]) == 1


def test_sem_assinatura_falha(tmp_path):
    chave, assinantes = _chaves(tmp_path)
    reg = _reg(tmp_path, "0.2.0")
    assert v.main(["--registro", str(reg), "--assinantes", str(assinantes)]) == 1


def test_regressao_de_latest_e_pega(tmp_path):
    atual = {"packages": [{"name": "x", "channels": {"latest": "0.1.0"}}]}
    base = {"packages": [{"name": "x", "channels": {"latest": "0.2.0"}}]}
    assert v.regressoes(atual, base)


def test_avanco_de_latest_passa(tmp_path):
    atual = {"packages": [{"name": "x", "channels": {"latest": "0.10.0"}}]}
    base = {"packages": [{"name": "x", "channels": {"latest": "0.9.0"}}]}
    assert v.regressoes(atual, base) == []


def test_registro_real_com_assinatura_e_sem_regressao():
    assert v.main([]) == 0
