# Changelog do repositório

Mudanças no repositório como um todo (catálogo, validador, CI, processo). Mudanças de cada pacote ficam em `pacotes/<nome>/CHANGELOG.md`.

## 2026-12-07

- Publicados no Quarry, versão 0.1.0 (beta): `url`, `csv`, `log`, `retry`, `uuid`, `ratelimit`, `jwt`, `hmac`, `migra`. Cada release é assinada com a chave `ofs-libs release` e conferida por `tools/verifica_releases.py`.
- `pacotes/url/ofs.claim` adicionado (faltava para o `ofs quarry publish`).
- `compressao`: falta de memória na tabela CRC-32 vira erro 13 (antes não era tratada). Continua fora do registro até o autor do MOON autorizar o uso do código.

## Não publicado

- Validador: confere `ofs.claim` contra o registro (nome, licença, versão, `main`), dependências e a lista de pacotes fora do registro.
- `tools/verifica_releases.py`: baixa cada release e confere sha256, tamanho e assinatura.
- CI: job de testes do validador, job `suites` (instala o `ofs` da release v3.0.11 do upstream, conferindo sha256) e job `releases` semanal.
- Catálogo: página de detalhe por pacote (`catalogo/pacote.html`), lista de pacotes fora do registro, busca.
- Suíte do ofsweb copiada para `pacotes/ofsweb/tests/`.
- Documentação: `docs/PROCESSO-DE-RELEASE.md`, `docs/CHAVES.md`, `docs/adr/INDICE.md`.
