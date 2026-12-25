# Changelog do repositório

Mudanças no repositório como um todo (catálogo, validador, CI, processo). Mudanças de cada pacote ficam em `pacotes/<nome>/CHANGELOG.md`.

## Não lançado

### 1.0 e correções (2026-12-25)

- `codificacao`, `hmac`, `xml`, `url`, `json`, `caminho`, `compressao`, `datas`, `crc` e `ofsweb` chegam a 1.0; os dependentes pedem `^1.0.0`.
- Fecha os achados pendentes da auditoria de 2026-12-10 (ver `docs/ANALISE-PACOTES-2026-12-10.md`).
- Correções de falhas que só apareciam com `ofs build`: `mcp`, `jwks`, `llm-cliente` e `estatistica`.
- Limitações do compilador encontradas: `cycle` sobre array de monólito entrega lixo; o nome de tipo `f64` falha (use `crystal`); no Linux, `OFS_LINK_LIBS` é ignorado, então pacotes com FFI só rodam com `ofs run`; `ofs_exit` não existe, o que impede compilar os programas de `docsite`, `sqlcli`, `automacao-cli`, `migra-cli` e `ssg`.

### Repositório

- `postgres`, `s3` e `webhook` não instalavam pelo Quarry: pediam `codificacao ^0.2.0` junto de `hmac`, que pedia `^0.1.0`. `tools/verifica_pacotes.py` passa a acusar faixa que não aceita a versão atual.
- 41 pacotes ganham versão nova, já publicada: em 33 deles o código do repositório já era diferente do publicado, e quem instalava recebia a versão antiga. A CI passa a comparar `lib/` com a release (`tools/verifica_releases.py`).
- `tools/verifica_pacotes.py` acusa pacote usado em `lib/` e não declarado em `[deps]`. Corrigido em `fila-trabalhos`, `mysql`, `proptest`, `smtp-cliente` e `totp`.
- `tools/publica.sh` publica também versão nova de pacote já registrado.
- A lista de pacotes do `README.md` é gerada por `tools/gera_status.py`, por categoria (`catalogo/categorias.json`), e conferida pela CI.
- Catálogo: 17 categorias no lugar de 640 tags no filtro; busca, área e ordem ficam na URL; a busca acha nomes de funções; a página do pacote mostra quem o usa e um exemplo.
- GitHub Pages publica só pelo GitHub Actions.
- `pacotes/ofsweb/` passa a ser o código oficial do ofsweb; o repositório separado e o `tools/sincroniza_ofsweb.sh` deixam de ser necessários.
- `ofs-logging` e `ofs-proptest-shrink` entram em `legado/`, com histórico.

### Pacotes

- Novos pacotes 0.1.0: `jwks` (RS256 e ES256 com as chaves do provedor), `scrypt`, `mcp`, `llm-cliente` e `nats`.
- Segurança: `smtp-cliente` com `tls = "exigir"` seguia sem cifra quando o servidor oferecia STARTTLS; `jwt` aceitava token vencido se houvesse espaço antes do `:` de `exp`. Ver `SEGURANCA-REVISAO.md`.
- `static` e `ofsweb` servem arquivos binários inteiros.
- Novo pacote `pix` 0.1.0: codigo copia e cola do Pix (BR Code): gera, le, confere e desenha o QR Code.
- Novo pacote `boleto` 0.1.0: linha digitavel e codigo de barras de boletos bancarios e de arrecadacao, com vencimento e valor.
- Novo pacote `nfe` 0.1.0: chave de acesso de NF-e, NFC-e e CT-e e leitura dos dados principais do XML da NF-e.
- Novo pacote `codigo-barras` 0.1.0: gera EAN-13, EAN-8, Code 128 e ITF (boleto) em SVG ou PNG.
- Novo pacote `jsonrpc` 0.1.0: Servidor e cliente JSON-RPC 2.0, com lotes e transporte por entrada e saida padrao (MCP e LSP).
- Novo pacote `openapi` 0.1.0: gera a descricao OpenAPI 3.1 a partir das rotas do ofsweb e dos esquemas do pacote schema.
- Novo pacote `oauth2` 0.1.0: login com conta de terceiros por OAuth 2.0 (authorization code com PKCE) e renovacao de token.
- Novo pacote `webhook` 0.1.0: assinatura e verificacao de webhooks no padrao Standard Webhooks, com janela contra repeticao.
- Novo pacote `s3` 0.1.0: cliente de armazenamento compativel com S3 (AWS, MinIO, R2): envia, baixa, apaga, lista e assina URLs.
- Novo pacote `postgres` 0.1.0: Cliente PostgreSQL pelo protocolo de rede 3.0: consultas com parametros, transacoes, SCRAM e MD5.
- Novo pacote `json-pointer` 0.1.0: JSON Pointer (RFC 6901) e JSON Patch (RFC 6902) sobre os nos da stdlib json.
- Novo pacote `cbor` 0.1.0: leitura e escrita de CBOR (RFC 8949) sobre Array<stone> de bytes.
- Novo pacote `protobuf` 0.1.0: leitura e escrita do formato binario do Protocol Buffers, campo a campo, sem compilador.
- Novo pacote `legendas` 0.1.0: leitura, escrita, conversao e deslocamento de legendas SRT e WebVTT.
- Novo pacote `grafico` 0.1.0: graficos de linhas e barras em SVG, e sparkline e barras em texto para o terminal.
- Novo pacote `union-find` 0.1.0: conjuntos disjuntos (union-find) com uniao por tamanho e compressao de caminho.
- Novo pacote `arvore-intervalos` 0.1.0: intervalos de inteiros com busca por ponto ou faixa (reservas, agendas, versoes).
- Novo pacote `hash-consistente` 0.1.0: anel de hash consistente para dividir chaves entre servidores, com pesos e copias.
- Novo pacote `hyperloglog` 0.1.0: contagem aproximada de itens distintos com memoria fixa (HyperLogLog).
- Novo pacote `geo` 0.1.0: distancia, rumo e destino entre coordenadas, geohash e ponto em poligono.
- `http-cliente` 0.1.1 e `https-cliente` 0.1.1: aceitam respostas `chunked` e enviam `Content-Length` em PUT e PATCH.
- `qrcode` 0.1.1: volta a compilar com `ofs build`.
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
