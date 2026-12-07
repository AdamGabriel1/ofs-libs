# Changelog do repositório

Mudanças no repositório como um todo (catálogo, validador, CI, processo). Mudanças de cada pacote ficam em `pacotes/<nome>/CHANGELOG.md`.

## Não publicado

- Validador: confere `ofs.claim` contra o registro (nome, licença, versão, `main`), dependências e a lista de pacotes fora do registro.
- `tools/verifica_releases.py`: baixa cada release e confere sha256, tamanho e assinatura.
- CI: job de testes do validador, job `suites` (instala o `ofs` da release v3.0.11 do upstream, conferindo sha256) e job `releases` semanal.
- Catálogo: página de detalhe por pacote (`catalogo/pacote.html`), lista de pacotes fora do registro, busca.
- Suíte do ofsweb copiada para `pacotes/ofsweb/tests/`.
- Documentação: `docs/PROCESSO-DE-RELEASE.md`, `docs/CHAVES.md`, `docs/adr/INDICE.md`.
