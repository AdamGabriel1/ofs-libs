"""Testes de verifica_releases sem rede. Rodar: python3 -m pytest tools/test_verifica_releases.py

baixa() é trocado por um fake; a assinatura usa ssh-keygen real com chaves geradas em tmp_path.
"""
import hashlib
import io
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

import verifica_releases as vr
from conftest import assinantes_com

URL = "https://example.invalid/pacote-0.1.0.tar.gz"
NOME_ARQ = "pacote-0.1.0.tar.gz"


def _assina(key: Path, arq: Path) -> bytes:
    # ssh-keygen pergunta antes de sobrescrever o .sig e sem tty recusa: apaga antes
    Path(str(arq) + ".sig").unlink(missing_ok=True)
    subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(key), "-n", "ofs-quarry", str(arq)],
                   check=True, capture_output=True)
    return Path(str(arq) + ".sig").read_bytes()


@pytest.fixture
def ambiente(tmp_path, monkeypatch, chave_ssh):
    """Chave confiável em allowed_signers, tarball de conteúdo conhecido e um fake de baixa()."""
    dados = b"conteudo do tarball"
    confiavel = chave_ssh("confiavel")
    signers = assinantes_com(tmp_path / "allowed_signers", confiavel)
    origem = tmp_path / "origem"
    origem.mkdir()
    fonte = origem / NOME_ARQ
    fonte.write_bytes(dados)
    sig_bom = _assina(confiavel, fonte)
    store = {URL: dados, URL + ".sig": sig_bom}
    chamadas: list[str] = []

    def fake_baixa(url, destino):
        chamadas.append(url)
        destino.write_bytes(store[url])  # URL desconhecida dá KeyError, que confere() reporta como falha

    monkeypatch.setattr(vr, "ASSINANTES", signers)
    monkeypatch.setattr(vr, "baixa", fake_baixa)
    monkeypatch.setenv("OFS_RELEASES_CACHE", str(tmp_path / "cache"))
    v = {"url": URL, "sha256": hashlib.sha256(dados).hexdigest(), "size": len(dados)}
    return {"dados": dados, "sig": sig_bom, "v": v, "store": store, "chamadas": chamadas,
            "tmp": tmp_path, "confiavel": confiavel}


def _pasta_tmp(ambiente):
    d = ambiente["tmp"] / "trabalho"
    d.mkdir(exist_ok=True)
    return d


def test_release_integra_passa(ambiente):
    assert vr.confere("pacote", "0.1.0", ambiente["v"], _pasta_tmp(ambiente)) == []
    assert len(ambiente["chamadas"]) == 2  # tarball e .sig baixados


def test_cache_com_sha_correto_e_reaproveitado(ambiente):
    cache = ambiente["tmp"] / "cache"
    cache.mkdir()
    (cache / NOME_ARQ).write_bytes(ambiente["dados"])
    (cache / (NOME_ARQ + ".sig")).write_bytes(ambiente["sig"])
    assert vr.confere("pacote", "0.1.0", ambiente["v"], _pasta_tmp(ambiente)) == []
    assert ambiente["chamadas"] == []  # nada foi baixado da rede


def test_cache_com_sha_errado_e_recusado(ambiente):
    cache = ambiente["tmp"] / "cache"
    cache.mkdir()
    (cache / NOME_ARQ).write_bytes(b"arquivo adulterado no cache")
    (cache / (NOME_ARQ + ".sig")).write_bytes(ambiente["sig"])
    assert vr.confere("pacote", "0.1.0", ambiente["v"], _pasta_tmp(ambiente)) == []
    assert ambiente["chamadas"] == [URL, URL + ".sig"]  # cache ignorado, baixou de novo


def test_sha_que_nao_bate_com_o_registro_e_reportado(ambiente):
    ambiente["v"]["sha256"] = "0" * 64
    erros = vr.confere("pacote", "0.1.0", ambiente["v"], _pasta_tmp(ambiente))
    assert any("sha256 não bate" in e for e in erros)


def test_assinatura_de_chave_fora_de_allowed_signers_e_reportada(ambiente, chave_ssh):
    intrusa = chave_ssh("intrusa")
    ambiente["store"][URL + ".sig"] = _assina(intrusa, ambiente["tmp"] / "origem" / NOME_ARQ)
    erros = vr.confere("pacote", "0.1.0", ambiente["v"], _pasta_tmp(ambiente))
    assert any("assinatura inválida" in e for e in erros)


def test_pacote_inexistente_nao_passa_como_ok(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["verifica_releases.py", "--pacote", "nao-existe"])
    assert vr.main() == 1
    assert "ERRO pacote 'nao-existe' não está no registro" in capsys.readouterr().out


def test_lib_diferente_do_publicado(tmp_path):
    pasta = tmp_path / "pacotes" / "pacote"
    (pasta / "lib").mkdir(parents=True)
    (pasta / "ofs.claim").write_text("name = pacote\nversion = 0.1.0\n", encoding="utf-8")
    (pasta / "lib" / "pacote.ofs").write_bytes(b"igual")
    arq = tmp_path / NOME_ARQ
    with tarfile.open(arq, "w:gz") as t:
        info = tarfile.TarInfo("lib/pacote.ofs")
        info.size = 5
        t.addfile(info, io.BytesIO(b"igual"))
    assert vr.lib_diferente("pacote", "0.1.0", arq, tmp_path) == []
    (pasta / "lib" / "pacote.ofs").write_bytes(b"mudou")
    assert vr.lib_diferente("pacote", "0.1.0", arq, tmp_path) == ["lib/pacote.ofs"]
    assert vr.lib_diferente("pacote", "0.0.9", arq, tmp_path) == []  # versão antiga pode diferir
