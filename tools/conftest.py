"""Fixtures e marker compartilhados pelos testes de tools/. Rodar: python3 -B -m pytest -p no:cacheprovider -q tools

Sem rede. Os testes que leem o repositório real estão marcados com @pytest.mark.repo_real;
para pular só eles: python3 -m pytest tools -m "not repo_real".
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
# Único ajuste de sys.path: deixa os módulos de tools/ importáveis nos testes.
sys.path.insert(0, str(RAIZ / "tools"))


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "repo_real: lê o repositório real (registry.json, pacotes/, keys/); "
                   "deselecione com -m 'not repo_real'")


def escreve_registro(raiz: Path, pacotes=()):
    """Grava registry.json (formato 2) com os pacotes dados."""
    (raiz / "registry.json").write_text(
        json.dumps({"version": "2", "packages": list(pacotes)}), encoding="utf-8")


@pytest.fixture
def repo_minimo(tmp_path):
    """Repo sem pacotes: registry.json vazio, pacotes/ e catalogo/nao-registrados.json vazios."""
    (tmp_path / "pacotes").mkdir()
    (tmp_path / "catalogo").mkdir()
    (tmp_path / "catalogo" / "nao-registrados.json").write_text("[]", encoding="utf-8")
    escreve_registro(tmp_path)
    return tmp_path


@pytest.fixture
def chave_ssh(tmp_path):
    """Fábrica de chaves ed25519 em tmp_path: chave_ssh(nome) -> caminho da chave privada.

    Pula o teste se ssh-keygen não existir. Use assinantes_com() para montar allowed_signers.
    """
    if shutil.which("ssh-keygen") is None:
        pytest.skip("precisa de ssh-keygen")

    def gera(nome: str) -> Path:
        chave = tmp_path / nome
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(chave)], check=True)
        # ssh-keygen -Y sign recusa chave legível por outros; com umask 0002 (ex.: codespace) sai 0644.
        chave.chmod(0o600)
        return chave

    return gera


def assinantes_com(arquivo: Path, *chaves: Path, identidade: str = "ofs-libs") -> Path:
    """Escreve um allowed_signers que confia nas chaves públicas dadas. Devolve o caminho."""
    linhas = [f"{identidade} {Path(str(c) + '.pub').read_text(encoding='utf-8').strip()}" for c in chaves]
    arquivo.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return arquivo
