# Changelog do repositório

Mudanças no repositório como um todo (catálogo, validador, CI, processo). Mudanças de cada pacote ficam em `pacotes/<nome>/CHANGELOG.md`.

## Não lançado

### Pacotes

- 65 pacotes novos em 0.1.0 (beta), ainda não publicados: `aead`, `ascii85`, `atores`, `automacao-cli`, `base58`, `bigint`, `blake2`, `bloom`, `busca-binaria`, `busca-texto`, `caminho-minimo`, `chacha20`, `circuit-breaker`, `complexos`, `crc`, `dados-orientado`, `data-hora-fuso`, `declarativo-regras`, `diff-binario`, `docs-br`, `feed`, `feriados-br`, `flags`, `fracoes`, `funcional`, `fuzz`, `genericos`, `html-sanitizar`, `iban`, `ical`, `id-curto`, `imagem-png`, `imutavel`, `logica`, `luhn`, `matriz`, `metricas`, `migra-cli`, `mock`, `moeda`, `numero-extenso`, `numeros-romanos`, `observa-arquivos`, `ofsweb-app`, `ofx`, `ordenacao`, `orm-leve`, `plural-pt`, `pool-conexoes`, `postgres`, `radical-pt`, `rastreio`, `reativo`, `robots`, `sequencia-hash`, `sitemap`, `sql-construtor`, `ssg`, `tempo-relativo`, `testes-bdd`, `tokenizador`, `ulid`, `unidades`, `vcard`, `x25519`.
- `tests/suite_lib.sh`: nova função `suite_exemplo`, que roda o exemplo do README na suíte.
- Novo `docs/DEFEITOS-OFS-3.0.27.md`, com os defeitos do compilador e do interpretador encontrados e os contornos.
- Novo pacote `decimal` 0.1.0 publicado no registro (release `quarry-decimal-0.1.0`).
- Novo pacote `etl` 0.1.0 publicado no registro (release `quarry-etl-0.1.0`).
- Novo pacote `fila-trabalhos` 0.1.0 publicado no registro (release `quarry-fila-trabalhos-0.1.0`).
- Novo pacote `maquina-estados` 0.1.0 publicado no registro (release `quarry-maquina-estados-0.1.0`).
- Novo pacote `mqtt` 0.1.0 publicado no registro (release `quarry-mqtt-0.1.0`).
- Novo pacote `binario` (leitura/escrita de inteiros e bytes em buffers crus, com limites; 64 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `jsonl` (JSON Lines com número da linha no erro; 41 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `pdf` (geração de PDF 1.4, subconjunto, com xref e `qpdf --check`; 64 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `base32` (RFC 4648 com e sem padding e a variante hex; 51 checagens); o `totp` passa a usá-lo (decodificação canônica estrita).
- Novo pacote `hkdf` (derivação de chaves HKDF, RFC 5869, com os vetores oficiais; 18 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `mime-tipos` (tipos MIME por extensão, RFC 6838; 79 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `form-urlencoded` (application/x-www-form-urlencoded da WHATWG; 39 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `arquivo-atomico` (gravação atômica de arquivo; 36 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `temporario` (temporários com escopo de remoção; 41 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `ip-rede` (IPv4/IPv6 e CIDR; 84 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `negociacao-http` (negociação de conteúdo, RFC 9110; 56 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `cache-http` (cabeçalhos de cache, RFC 9111; 60 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `fs-walk` (percursos recursivos com filtros; 51 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `snapshot` (testes de snapshot, atualização sempre explícita; 30 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `fixtures` (carga de dados de teste; 28 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `trie` (árvore de prefixos; 41 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `normalizacao-unicode` (NFC/NFD/NFKC/NFKD, UAX #15; 30 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `entrada-terminal` (prompts interativos; senha sem eco pede terminal e recusa sem ele; 20 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `qrcode` (QR Code ISO/IEC 18004, modo byte, níveis L-M-Q-H, versões 1-10, matriz/ASCII/SVG; 67 checagens contra a referência da biblioteca `qrcode` do Python), publicado no registro (0.1.0, beta).
- Novo pacote `smtp-cliente` (SMTP RFC 5321 com STARTTLS e AUTH LOGIN/PLAIN; credenciais só dentro de TLS; 25 checagens), publicado no registro (0.1.0, beta).
- Novo pacote `ed25519` (assinaturas RFC 8032 sobre OpenSSL em runtime, canal beta com aviso de revisão independente; 27 checagens com os vetores oficiais), publicado no registro (0.1.0, beta).
- `ofsweb`: o canônico passa a ser o repositório `ofsweb/` (git próprio). `pacotes/ofsweb` vira espelho de `lib/`, `tests/` e `examples/`, com aviso de depreciação no README e no CHANGELOG. Antes de espelhar, as correções que só existiam aqui (hooks, link simbólico, sessão lazy, liberação de memória, `req.body` de chunked) foram trazidas para o canônico. Sessões em disco opcionais (`session_store`, `session_ttl`).
- Novo pacote `datas` (parser e formatação ISO 8601, 29 checagens), publicado no Quarry em 0.1.0 (beta).
- Pacotes `oes-odl` e 18 bibliotecas (commit `7247582`) estão no registro como 0.1.0 (beta). Lista completa no `README.md`.
- `json` e `cor-terminal` com `CHANGELOG.md`, `docs/adr/` e testes (commit `ab6af0f`).
- `compressao` passa a ter `ofs.claim` com licença Apache-2.0, autorizada pelo autor do MOON na PR #1. Publicado no Quarry em 0.1.0.
- `redis/tests/run.sh`: porta 19601 ocupada mostra o processo dono.
- Publicado no Quarry o pacote `multipart` em 0.1.0 (beta).
- Novas versões 0.1.1 no Quarry (publicações de 2026-12-09/10): `semver`, `url`, `ratelimit`, `retry`, `migra` e `sqlcli`.

### Validador e CI

- `tools/valida_registro.py` confere que toda pasta em `pacotes/` tem `ofs.claim` e está no registro ou em `catalogo/nao-registrados.json`. Também confere versões: `ofs.claim` bate com o registro (name, version, main, license), canais apontam para versões existentes, e dependências têm versão compatível com a faixa, sem ciclos.
- `tools/test_valida_registro.py`: testes do validador.
- `tools/gera_status.py` gera `catalogo/status.json`; a CI confere se está em dia. Nova página `catalogo/status.html` com a situação de cada pacote.
- `tools/verifica_releases.py`: `OFS_RELEASES_CACHE` reaproveita tarballs já baixados (sha256 e assinatura continuam conferidos). O job `releases` da CI usa esse cache.

### Publicação

- `tools/publica.sh <pacote>`: roda testes, empacota, assina e confere a assinatura. Sem `--confirmar` não envia nada; com `--confirmar` cria a release e atualiza `registry.json`.
- `docs/PROCESSO-DE-RELEASE.md`: passos de assinatura, release e registro passam a ser feitos por `tools/publica.sh`. A raiz de confiança é `keys/allowed_signers` do repositório.

### Documentação

- `README.md`: descrição do projeto como catálogo comunitário de bibliotecas para OFS; tabela de pacotes atualizada a partir de `catalogo/status.json` (situação e versão), com as linhas de `datas`, `json` e `cor-terminal`; seção "Como propor uma nova biblioteca".
- `docs/adr/INDICE.md`: linhas de `cor-terminal` e `json`.
- Sobreposição de logging: o repositório `ofs-logging` (`ofslog`) tem nota no README apontando o pacote `log` (`pacotes/log`) como canônico para novos usos. `ofslog` segue sem mudança de API e sem migração automática.

## 2026-12-07

- Publicados no Quarry, versão 0.1.0 (beta): `url`, `csv`, `log`, `retry`, `uuid`, `ratelimit`, `jwt`, `hmac`, `migra`. Cada release é assinada com a chave `ofs-libs release` e conferida por `tools/verifica_releases.py`.
- `pacotes/url/ofs.claim` adicionado (faltava para o `ofs quarry publish`).
- `compressao`: falta de memória na tabela CRC-32 vira erro 13 (antes não era tratada). Nota de licença: a autorização do autor do MOON para o DEFLATE sob Apache 2.0 está na PR #1; o pacote foi publicado depois (0.1.0).
