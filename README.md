# ofs-libs

Catálogo de bibliotecas da comunidade OFS. Cada biblioteca fica em `pacotes/<nome>/` com o mesmo formato:
`lib/` (código), `tests/run.sh` (suíte), `ofs.claim` (manifesto do Quarry), `README.md`, `docs/adr/` (decisões).

- Catálogo online: `catalogo/` (publicado com GitHub Pages, lê `registry.json`).
- Registro do Quarry: `registry.json` (formato 2). Pacotes publicados como releases `quarry-<nome>-<versão>`.
- Licença: Apache 2.0 (`LICENSE`). Origens de código copiado em `NOTICE`.
- Problema de runtime aberto: issue #3 do repositório da linguagem ([Obsidian-Fault-Script](https://github.com/Samwns/Obsidian-Fault-Script/issues/3)).

## Pacotes

| Pacote | Status | O que é | Pasta | Testes |
|---|---|---|---|---|
| `ofsweb` | registrado (beta 0.1.0) | Microframework HTTP para OFS. Fonte também em AdamGabriel1/ofsweb | `pacotes/ofsweb/` | (no projeto de origem) |
| `pcombinator` | registrado (beta 0.1.0) | Parser combinators | `pacotes/pcombinator/` | `bash pacotes/pcombinator/tests/run.sh` |
| `regex` | registrado (beta 0.1.0) | Expressões regulares sem retrocesso (Thompson + Pike) | `pacotes/regex/` | `bash pacotes/regex/tests/run.sh` |
| `compressao` | não registrado | DEFLATE, zlib, gzip, Adler-32 e CRC-32. Interop precisa de `python3` | `pacotes/compressao/` | `bash pacotes/compressao/tests/run.sh` |
| `websocket` | registrado (beta 0.2.0) | Servidor e cliente WebSocket (RFC 6455) em loopback. Depende de `ofsweb` e `codificacao` | `pacotes/websocket/` | `bash pacotes/websocket/tests/run.sh` |
| `redis` | registrado (beta 0.1.0) | Cliente Redis RESP2. Depende de `ofsweb`; testes usam servidor falso na porta 19601 | `pacotes/redis/` | `bash pacotes/redis/tests/run.sh` |
| `semver` | registrado (beta 0.1.0) | Versões e faixas semver (`^`, `~`, comparadores) | `pacotes/semver/` | `bash pacotes/semver/tests/run.sh` |
| `toml` | registrado (beta 0.1.0) | Subconjunto de TOML para ofs.claim e configs | `pacotes/toml/` | `bash pacotes/toml/tests/run.sh` |
| `ofstest` | registrado (beta 0.1.0) | Harness de testes com PASS/FAIL e resumo | `pacotes/ofstest/` | `bash pacotes/ofstest/tests/run.sh` |
| `templates` | registrado (beta 0.1.0) | Substituição de `{{campos}}` com escape HTML | `pacotes/templates/` | `bash pacotes/templates/tests/run.sh` |
| `codificacao` | registrado (beta 0.1.0) | Base64 e SHA-1 sobre bytes | `pacotes/codificacao/` | `bash pacotes/codificacao/tests/run.sh` |
| `lru` | registrado (beta 0.1.0) | Cache LRU de tamanho limitado | `pacotes/lru/` | `bash pacotes/lru/tests/run.sh` |
| `url` | novo, não publicado | Percent-encoding, decodificação estrita e divisão de URL/query | `pacotes/url/` | `bash pacotes/url/tests/run.sh` |
| `csv` | novo, não publicado | Leitura e escrita de CSV (RFC 4180) | `pacotes/csv/` | `bash pacotes/csv/tests/run.sh` |
| `log` | novo, não publicado | Logger com níveis, texto ou JSON e redação de campos sensíveis | `pacotes/log/` | `bash pacotes/log/tests/run.sh` |
| `retry` | novo, não publicado | Retry com backoff exponencial, jitter e prazo absoluto | `pacotes/retry/` | `bash pacotes/retry/tests/run.sh` |
| `uuid` | novo, não publicado | UUID v4 e v7 com validação, sobre `random.secure_bytes` | `pacotes/uuid/` | `bash pacotes/uuid/tests/run.sh` |
| `ratelimit` | novo, não publicado | Token bucket por chave, sobre `lru` | `pacotes/ratelimit/` | `bash pacotes/ratelimit/tests/run.sh` |
| `hmac` | novo, não publicado | HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib | `pacotes/hmac/` | `bash pacotes/hmac/tests/run.sh` |
| `jwt` | novo, não publicado | JWT HS256 com `exp` e comparação em tempo constante | `pacotes/jwt/` | `bash pacotes/jwt/tests/run.sh` |
| `migra` | novo, não publicado | Migrações versionadas para sqlite, cada uma em transação | `pacotes/migra/` | `bash pacotes/migra/tests/run.sh` |
| `cli` | registrado (beta 0.1.0) | Leitura de argumentos (`--opcao=valor`, flags, posicionais) | `pacotes/cli/` | `bash pacotes/cli/tests/run.sh` |

Rodar tudo: `bash tests/run_all.sh`. Os testes de `websocket` e `redis` abrem portas fixas em 127.0.0.1;
se alguma estiver ocupada, o teste correspondente falha.

`compressao` não entra no registro porque deflate vem da stdlib, que veio do Moon (licença não verificada).
`websocket` e `redis` declaram `ofsweb` em `[deps]`, então `ofs quarry add` instala as duas dependências juntas.

## Usar com o Quarry

O registro deste repositório é o padrão de comparação. Para instalar um pacote de dentro de um projeto:

```bash
OFS_QUARRY_REGISTRY=https://raw.githubusercontent.com/AdamGabriel1/ofs-libs/main/registry.json \
OFS_QUARRY_ALLOWED_SIGNERS=/caminho/ofs-libs/keys/allowed_signers \
ofs quarry add regex
```

O `ofs quarry` precisa de um fonte do OFS (`ofs/tools/quarry.ofs`). Nesta máquina ele está ligado em `~/.local/lib/ofs/src`, e a chave confiável fica em `~/.config/ofs/allowed_signers`.

Os pacotes são assinados (`ssh-keygen -Y sign -n ofs-quarry`). A chave pública está em `keys/allowed_signers`.
A cópia do Quarry usada aqui está em `tools/quarry/` (ver lá a origem, o `OFS_SOURCE` e a licença).

## Publicar um pacote novo

1. Crie `pacotes/<nome>/` com `lib/`, `tests/run.sh`, `ofs.claim`, `README.md` e `LICENSE`.
2. Rode a suíte do pacote e `bash tests/run_all.sh`.
3. Gere o `.tar.gz` com `ofs quarry publish` (ele usa `ofs.claim` e o `include`) e assine o `.sig`.
4. Publique o `.tar.gz` e o `.sig` como release `quarry-<nome>-<versão>`.
5. Adicione a entrada em `registry.json` e rode `python3 tools/valida_registro.py`.

O validador confere a estrutura do registro e também que `pacotes/<nome>/ofs.claim` e o arquivo `main` existem.

## Contribuir

Abra um pull request. A CI roda o validador do registro. A suíte de cada pacote deve passar localmente antes.

## Licença

Apache 2.0. Veja `LICENSE` e `NOTICE`.
