# Changelog do repositório

Mudanças no repositório como um todo (catálogo, validador, CI, processo). Mudanças de cada pacote ficam em `pacotes/<nome>/CHANGELOG.md`.

## Não lançado

- Validador: `tools/valida_registro.py` confere que toda pasta em `pacotes/` tem `ofs.claim` e está no registro ou em `catalogo/nao-registrados.json`. Também confere versões: `ofs.claim` bate com o registro (name, version, main, license), canais apontam para versões existentes, e dependências têm versão compatível com a faixa, sem ciclos.
- `compressao` passa a ter `ofs.claim` (licença `SEM-LICENCA`, fora do registro até a autorização do autor do MOON).
- `tools/publica.sh <pacote>`: roda testes, empacota, assina e confere a assinatura. Sem `--confirmar` não envia nada; com `--confirmar` cria a release e atualiza `registry.json`.
- `tools/verifica_releases.py`: `OFS_RELEASES_CACHE` reaproveita tarballs já baixados (sha256 e assinatura continuam conferidos). O job `releases` da CI usa esse cache.
- `pacotes/redis/tests/run.sh`: porta 19601 ocupada mostra o processo dono.
- `tools/gera_status.py` gera `catalogo/status.json`; a CI confere se está em dia. Nova página `catalogo/status.html` com a situação de cada pacote.
- Novo pacote `datas` (parser e formatação ISO 8601, 26 testes), publicado no Quarry em 0.1.0 (beta).
- `tools/test_valida_registro.py`: testes do validador.
- `README.md`: tabela de pacotes atualizada a partir de `catalogo/status.json` (situação e versão), com a linha de `datas`. Procedimento de publicação aponta para `tools/publica.sh`.
- `docs/PROCESSO-DE-RELEASE.md`: passos de assinatura, release e registro passam a ser feitos por `tools/publica.sh`. A raiz de confiança é `keys/allowed_signers` do repositório.
- `README.md`: descrição do projeto como catálogo comunitário de bibliotecas para OFS; linhas de `sqlcli` e `docsite` (fora do registro); seção "Como propor uma nova biblioteca". Nota de pesquisa T01 em `docs/pesquisa/novas-bibliotecas.md`.

## 2026-12-07

- Publicados no Quarry, versão 0.1.0 (beta): `url`, `csv`, `log`, `retry`, `uuid`, `ratelimit`, `jwt`, `hmac`, `migra`. Cada release é assinada com a chave `ofs-libs release` e conferida por `tools/verifica_releases.py`.
- `pacotes/url/ofs.claim` adicionado (faltava para o `ofs quarry publish`).
- `compressao`: falta de memória na tabela CRC-32 vira erro 13 (antes não era tratada). Continua fora do registro até o autor do MOON autorizar o uso do código.
