# ofs-libs

Projeto comunitário de bibliotecas para a linguagem [OFS](https://github.com/Samwns/Obsidian-Fault-Script). Reúne pacotes de uso geral (HTTP, parsers, formatos de dados, criptografia, testes e outros) e os distribui pelo gerenciador de pacotes Quarry.

Cada biblioteca fica em `pacotes/<nome>/` com o mesmo formato:
`lib/` (código), `tests/run.sh` (suíte), `ofs.claim` (manifesto do Quarry), `README.md`, `docs/adr/` (decisões).

- Catálogo online: `catalogo/` (GitHub Pages, branch `main`, raiz do repositório; a página fica em `https://adamgabriel1.github.io/ofs-libs/catalogo/`). A página lê `../registry.json` (o registro na raiz do site, `/ofs-libs/registry.json`). Isso funciona porque o Pages serve a raiz do repositório; se o Pages passar a publicar só `catalogo/`, esse caminho quebra.
- Registro do Quarry: `registry.json` (formato 2). Pacotes publicados como releases `quarry-<nome>-<versão>`.
- Licença: Apache 2.0 (`LICENSE`). Origens de código copiado em `NOTICE`.
- Problema de runtime aberto: issue #3 do repositório da linguagem ([Obsidian-Fault-Script](https://github.com/Samwns/Obsidian-Fault-Script/issues/3)).

## Pacotes

| Pacote | Status | O que é | Pasta | Testes |
|---|---|---|---|---|
| `ofsweb` | publicado, 0.1.0 (beta) | Microframework HTTP para OFS. Fonte também em AdamGabriel1/ofsweb | `pacotes/ofsweb/` | (no projeto de origem) |
| `pcombinator` | publicado, 0.1.0 (beta) | Parser combinators | `pacotes/pcombinator/` | `bash pacotes/pcombinator/tests/run.sh` |
| `regex` | publicado, 0.1.0 (beta) | Expressões regulares sem retrocesso (Thompson + Pike) | `pacotes/regex/` | `bash pacotes/regex/tests/run.sh` |
| `compressao` | fora do registro | DEFLATE, zlib, gzip, Adler-32 e CRC-32. Interop precisa de `python3` | `pacotes/compressao/` | `bash pacotes/compressao/tests/run.sh` |
| `websocket` | publicado, latest 0.2.0 (beta 0.1.0) | Servidor e cliente WebSocket (RFC 6455) em loopback. Depende de `ofsweb` e `codificacao` | `pacotes/websocket/` | `bash pacotes/websocket/tests/run.sh` |
| `redis` | publicado, 0.1.0 (beta) | Cliente Redis RESP2. Depende de `ofsweb`; testes usam servidor falso na porta 19601 | `pacotes/redis/` | `bash pacotes/redis/tests/run.sh` |
| `semver` | publicado, 0.1.0 (beta) | Versões e faixas semver (`^`, `~`, comparadores) | `pacotes/semver/` | `bash pacotes/semver/tests/run.sh` |
| `toml` | publicado, 0.1.0 (beta) | Subconjunto de TOML para ofs.claim e configs | `pacotes/toml/` | `bash pacotes/toml/tests/run.sh` |
| `ofstest` | publicado, 0.1.0 (beta) | Harness de testes com PASS/FAIL e resumo | `pacotes/ofstest/` | `bash pacotes/ofstest/tests/run.sh` |
| `templates` | publicado, 0.1.0 (beta) | Substituição de `{{campos}}` com escape HTML | `pacotes/templates/` | `bash pacotes/templates/tests/run.sh` |
| `codificacao` | publicado, 0.1.0 (beta) | Base64 e SHA-1 sobre bytes | `pacotes/codificacao/` | `bash pacotes/codificacao/tests/run.sh` |
| `lru` | publicado, 0.1.0 (beta) | Cache LRU de tamanho limitado | `pacotes/lru/` | `bash pacotes/lru/tests/run.sh` |
| `url` | publicado, 0.1.0 (beta) | Percent-encoding, decodificação estrita e divisão de URL/query | `pacotes/url/` | `bash pacotes/url/tests/run.sh` |
| `csv` | publicado, 0.1.0 (beta) | Leitura e escrita de CSV (RFC 4180) | `pacotes/csv/` | `bash pacotes/csv/tests/run.sh` |
| `log` | publicado, 0.1.0 (beta) | Logger com níveis, texto ou JSON e redação de campos sensíveis | `pacotes/log/` | `bash pacotes/log/tests/run.sh` |
| `retry` | publicado, 0.1.0 (beta) | Retry com backoff exponencial, jitter e prazo absoluto | `pacotes/retry/` | `bash pacotes/retry/tests/run.sh` |
| `uuid` | publicado, 0.1.0 (beta) | UUID v4 e v7 com validação, sobre `random.secure_bytes` | `pacotes/uuid/` | `bash pacotes/uuid/tests/run.sh` |
| `ratelimit` | publicado, 0.1.0 (beta) | Token bucket por chave, sobre `lru` | `pacotes/ratelimit/` | `bash pacotes/ratelimit/tests/run.sh` |
| `hmac` | publicado, 0.1.0 (beta) | HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib | `pacotes/hmac/` | `bash pacotes/hmac/tests/run.sh` |
| `jwt` | publicado, 0.1.0 (beta) | JWT HS256 com `exp` e comparação em tempo constante | `pacotes/jwt/` | `bash pacotes/jwt/tests/run.sh` |
| `migra` | publicado, 0.1.0 (beta) | Migrações versionadas para sqlite, cada uma em transação | `pacotes/migra/` | `bash pacotes/migra/tests/run.sh` |
| `cli` | publicado, 0.1.0 (beta) | Leitura de argumentos (`--opcao=valor`, flags, posicionais) | `pacotes/cli/` | `bash pacotes/cli/tests/run.sh` |
| `datas` | publicado, 0.1.0 (beta) | Parser e formatação de datas ISO 8601, com ano bissexto | `pacotes/datas/` | `bash pacotes/datas/tests/run.sh` |
| `sqlcli` | fora do registro | CLI de consultas SELECT em sqlite, com migrações via `migra` (publicado) | `pacotes/sqlcli/` | `bash pacotes/sqlcli/tests/run.sh` |
| `docsite` | fora do registro | Gera um site estático com índice e página por pacote, a partir dos README | `pacotes/docsite/` | `bash pacotes/docsite/tests/run.sh` |
| `glob` | fora do registro, 0.1.0 (beta) | Casamento de caminhos com `*`, `**` e `?` | `pacotes/glob/` | `bash pacotes/glob/tests/run.sh` |
| `slug` | fora do registro, 0.1.0 (beta) | Texto para slug de URL, com remoção de acentos (alfabeto latino) | `pacotes/slug/` | `bash pacotes/slug/tests/run.sh` |
| `heap` | fora do registro, 0.1.0 (beta) | Min-heap de `stone` (outros tipos: copiar o bloco) | `pacotes/heap/` | `bash pacotes/heap/tests/run.sh` |
| `ini` | fora do registro, 0.1.0 (beta) | Leitura de INI e `.env` (seções, comentários, aspas) | `pacotes/ini/` | `bash pacotes/ini/tests/run.sh` |
| `sha512` | fora do registro, 0.1.0 (beta) | SHA-512 (FIPS 180-4) | `pacotes/sha512/` | `bash pacotes/sha512/tests/run.sh` |
| `markdown` | fora do registro, 0.1.0 (beta) | Subconjunto de Markdown para HTML, com escape e links seguros | `pacotes/markdown/` | `bash pacotes/markdown/tests/run.sh` |
| `cron` | fora do registro, 0.1.0 (beta) | Expressões cron de 5 campos e próximo disparo (só UTC) | `pacotes/cron/` | `bash pacotes/cron/tests/run.sh` |
| `oop` | fora do registro, 0.1.0 (beta) | Padrões de POO sobre OFS: classes, herança por composição, interfaces, decorators e geradores | `pacotes/oop/` | `bash pacotes/oop/tests/run.sh` |

Rodar tudo: `bash tests/run_all.sh`. Os testes de `websocket` e `redis` abrem portas fixas em 127.0.0.1;
se alguma estiver ocupada, o teste correspondente falha.

`compressao` está fora do registro porque o código foi portado do MOON, que não tem licença (ver `catalogo/status.json`).
`sqlcli` e `docsite` têm `ofs.claim` mas ainda não foram publicados no Quarry (ver `catalogo/nao-registrados.json`).
`websocket` e `redis` declaram `ofsweb` em `[deps]`, então `ofs quarry add` instala as duas dependências juntas.

## Usar com o Quarry

O registro deste repositório é o padrão de comparação. Para instalar um pacote de dentro de um projeto:

```bash
OFS_QUARRY_REGISTRY=https://raw.githubusercontent.com/AdamGabriel1/ofs-libs/main/registry.json \
OFS_QUARRY_ALLOWED_SIGNERS=/caminho/ofs-libs/keys/allowed_signers \
ofs quarry add regex
```

O `ofs quarry` precisa de um fonte do OFS (`ofs/tools/quarry.ofs`). Nesta máquina ele está ligado em `~/.local/lib/ofs/src`. A raiz de confiança é `keys/allowed_signers` deste repositório; `~/.config/ofs/allowed_signers` é só uma cópia local dela.

Os pacotes são assinados (`ssh-keygen -Y sign -n ofs-quarry`). A chave pública está em `keys/allowed_signers`.
A cópia do Quarry usada aqui está em `tools/quarry/` (ver lá a origem, o `OFS_SOURCE` e a licença).

## Publicar um pacote novo

1. Crie `pacotes/<nome>/` com `lib/`, `tests/run.sh`, `ofs.claim`, `README.md` e `LICENSE`.
2. Rode a suíte do pacote e `bash tests/run_all.sh`.
3. Faça commit e push do pacote.
4. Rode `OFS_SOURCE=<repo do ofs> tools/publica.sh <nome>` (dry-run: testes, empacotamento, assinatura e conferência, sem enviar nada) e, se estiver certo, `tools/publica.sh <nome> --confirmar` (cria a release `quarry-<nome>-<versão>` e atualiza `registry.json`).
5. Atualize `catalogo/status.json` com `python3 tools/gera_status.py`.

O passo a passo completo, com o que conferir em cada etapa, está em `docs/PROCESSO-DE-RELEASE.md`. O validador (`python3 tools/valida_registro.py`) confere a estrutura do registro e também que `pacotes/<nome>/ofs.claim` e o arquivo `main` existem.

## Contribuir

Abra um pull request. A CI roda o validador do registro. A suíte de cada pacote deve passar localmente antes.

### Como propor uma nova biblioteca

1. Confira antes se a função já existe. A nota `docs/pesquisa/novas-bibliotecas.md` lista o que o catálogo e a stdlib do OFS já cobrem, os candidatos avaliados e os descartados.
2. Proponha o pacote pelo repositório, com nome, o que ele faz, dependências previstas e licença.
3. Crie `pacotes/<nome>/` seguindo "Publicar um pacote novo" acima.
4. Para a release e o registro, siga `docs/PROCESSO-DE-RELEASE.md`.

## Licença

Apache 2.0. Veja `LICENSE` e `NOTICE`.
