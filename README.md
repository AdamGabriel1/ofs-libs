# ofs-libs

Projeto comunitário de bibliotecas para a linguagem [OFS](https://github.com/Samwns/Obsidian-Fault-Script). Reúne pacotes de uso geral (HTTP, parsers, formatos de dados, criptografia, testes e outros) e os distribui pelo gerenciador de pacotes Quarry.

Cada biblioteca fica em `pacotes/<nome>/` com `lib/` (código), `tests/run.sh` (suíte), `ofs.claim` (manifesto do Quarry) e `README.md`. A pasta `docs/adr/` (decisões) pode existir.

- Portal online: `https://adamgabriel1.github.io/ofs-libs/catalogo/`. O GitHub Actions monta o site do GitHub Pages a partir da `main`. O catálogo, detalhes, filtros e status leem `../registry.json` e `status.json` diretamente. A página `catalogo/publicar.html` gera o manifesto e os comandos para propor um pacote por PR. O login e a revisão acontecem no GitHub. Guia: [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Registro do Quarry: `registry.json` (formato 2). Pacotes publicados como releases `quarry-<nome>-<versão>`.
- Licença: Apache 2.0 (`LICENSE`). Origens de código copiado em `NOTICE`.
- Problema de runtime aberto: issue #3 do repositório da linguagem ([Obsidian-Fault-Script](https://github.com/Samwns/Obsidian-Fault-Script/issues/3)).

## Pacotes

| Pacote | Status | O que é | Pasta | Testes |
|---|---|---|---|---|
| `ofsweb` | publicado, 0.1.0 (beta) | Microframework HTTP para OFS. Fonte também em AdamGabriel1/ofsweb | `pacotes/ofsweb/` | (no projeto de origem) |
| `pcombinator` | publicado, 0.1.0 (beta) | Parser combinators | `pacotes/pcombinator/` | `bash pacotes/pcombinator/tests/run.sh` |
| `regex` | publicado, 0.1.0 (beta) | Expressões regulares sem retrocesso (Thompson + Pike) | `pacotes/regex/` | `bash pacotes/regex/tests/run.sh` |
| `compressao` | publicado, 0.1.0 (beta) | DEFLATE, zlib, gzip, Adler-32 e CRC-32. Interop precisa de `python3` | `pacotes/compressao/` | `bash pacotes/compressao/tests/run.sh` |
| `websocket` | publicado, latest 0.2.0 (beta 0.1.0) | Servidor e cliente WebSocket (RFC 6455) em loopback. Depende de `ofsweb` e `codificacao` | `pacotes/websocket/` | `bash pacotes/websocket/tests/run.sh` |
| `redis` | publicado, 0.1.0 (beta) | Cliente Redis RESP2. Depende de `ofsweb`; testes usam servidor falso na porta 19601 | `pacotes/redis/` | `bash pacotes/redis/tests/run.sh` |
| `semver` | publicado, 0.1.1 (beta) | Versões e faixas semver (`^`, `~`, comparadores) | `pacotes/semver/` | `bash pacotes/semver/tests/run.sh` |
| `toml` | publicado, 0.1.0 (beta) | Subconjunto de TOML para ofs.claim e configs | `pacotes/toml/` | `bash pacotes/toml/tests/run.sh` |
| `ofstest` | publicado, 0.1.0 (beta) | Harness de testes com PASS/FAIL e resumo | `pacotes/ofstest/` | `bash pacotes/ofstest/tests/run.sh` |
| `templates` | publicado, 0.1.0 (beta) | Substituição de `{{campos}}` com escape HTML | `pacotes/templates/` | `bash pacotes/templates/tests/run.sh` |
| `codificacao` | publicado, 0.2.0 (beta) | Base64 e SHA-1 sobre bytes | `pacotes/codificacao/` | `bash pacotes/codificacao/tests/run.sh` |
| `lru` | publicado, 0.1.0 (beta) | Cache LRU de tamanho limitado | `pacotes/lru/` | `bash pacotes/lru/tests/run.sh` |
| `url` | publicado, 0.1.1 (beta) | Percent-encoding, decodificação estrita e divisão de URL/query | `pacotes/url/` | `bash pacotes/url/tests/run.sh` |
| `csv` | publicado, 0.1.0 (beta) | Leitura e escrita de CSV (RFC 4180) | `pacotes/csv/` | `bash pacotes/csv/tests/run.sh` |
| `log` | publicado, 0.1.0 (beta) | Logger com níveis, texto ou JSON e redação de campos sensíveis | `pacotes/log/` | `bash pacotes/log/tests/run.sh` |
| `retry` | publicado, 0.1.1 (beta) | Retry com backoff exponencial, jitter e prazo absoluto | `pacotes/retry/` | `bash pacotes/retry/tests/run.sh` |
| `uuid` | publicado, 0.1.0 (beta) | UUID v4 e v7 com validação, sobre `random.secure_bytes` | `pacotes/uuid/` | `bash pacotes/uuid/tests/run.sh` |
| `ratelimit` | publicado, 0.1.1 (beta) | Token bucket por chave, sobre `lru` | `pacotes/ratelimit/` | `bash pacotes/ratelimit/tests/run.sh` |
| `hmac` | publicado, 0.1.0 (beta) | HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib | `pacotes/hmac/` | `bash pacotes/hmac/tests/run.sh` |
| `jwt` | publicado, 0.1.0 (beta) | JWT HS256 com `exp` e comparação em tempo constante | `pacotes/jwt/` | `bash pacotes/jwt/tests/run.sh` |
| `migra` | publicado, 0.1.1 (beta) | Migrações versionadas para sqlite, cada uma em transação | `pacotes/migra/` | `bash pacotes/migra/tests/run.sh` |
| `cli` | publicado, 0.1.0 (beta) | Leitura de argumentos (`--opcao=valor`, flags, posicionais) | `pacotes/cli/` | `bash pacotes/cli/tests/run.sh` |
| `datas` | publicado, 0.1.0 (beta) | Parser e formatação de datas ISO 8601, com ano bissexto | `pacotes/datas/` | `bash pacotes/datas/tests/run.sh` |
| `sqlcli` | publicado, 0.1.1 (beta) | CLI de consultas SELECT em sqlite, com migrações via `migra` (publicado) | `pacotes/sqlcli/` | `bash pacotes/sqlcli/tests/run.sh` |
| `docsite` | publicado, 0.1.0 (beta) | Gera um site estático com índice e página por pacote, a partir dos README | `pacotes/docsite/` | `bash pacotes/docsite/tests/run.sh` |
| `glob` | publicado, 0.1.0 (beta) | Casamento de caminhos com `*`, `**` e `?` | `pacotes/glob/` | `bash pacotes/glob/tests/run.sh` |
| `slug` | publicado, 0.1.0 (beta) | Texto para slug de URL, com remoção de acentos (alfabeto latino) | `pacotes/slug/` | `bash pacotes/slug/tests/run.sh` |
| `heap` | publicado, 0.1.0 (beta) | Min-heap de `stone` (outros tipos: copiar o bloco) | `pacotes/heap/` | `bash pacotes/heap/tests/run.sh` |
| `ini` | publicado, 0.1.0 (beta) | Leitura de INI e `.env` (seções, comentários, aspas) | `pacotes/ini/` | `bash pacotes/ini/tests/run.sh` |
| `sha512` | publicado, 0.1.0 (beta) | SHA-512 (FIPS 180-4) | `pacotes/sha512/` | `bash pacotes/sha512/tests/run.sh` |
| `markdown` | publicado, 0.1.0 (beta) | Subconjunto de Markdown para HTML, com escape e links seguros | `pacotes/markdown/` | `bash pacotes/markdown/tests/run.sh` |
| `cron` | publicado, 0.1.0 (beta) | Expressões cron de 5 campos e próximo disparo (só UTC) | `pacotes/cron/` | `bash pacotes/cron/tests/run.sh` |
| `oop` | publicado, 0.1.0 (beta) | Padrões de POO sobre OFS: classes, herança por composição, interfaces, decorators e geradores | `pacotes/oop/` | `bash pacotes/oop/tests/run.sh` |
| `oes-odl` | publicado, 0.1.0 (beta) | Compila `.oes` para CSS e `.odl` para HTML5, chamando as ferramentas `oesc.ofs` e `odlc.ofs` do ofs | `pacotes/oes-odl/` | `bash pacotes/oes-odl/tests/run.sh` |
| `caminho` | publicado, 0.1.0 (beta) | Manipulação de caminhos como texto (separador `/`), sem consultar o disco | `pacotes/caminho/` | `bash pacotes/caminho/tests/run.sh` |
| `processo` | publicado, 0.1.0 (beta) | Executa um comando externo e devolve stdout, stderr, código de saída, duração e timeout | `pacotes/processo/` | `bash pacotes/processo/tests/run.sh` |
| `hex` | publicado, 0.1.0 (beta) | Codificação e decodificação hexadecimal (base16) de bytes | `pacotes/hex/` | `bash pacotes/hex/tests/run.sh` |
| `levenshtein` | publicado, 0.1.0 (beta) | Distância de edição (Levenshtein) e busca aproximada, por caractere Unicode | `pacotes/levenshtein/` | `bash pacotes/levenshtein/tests/run.sh` |
| `random` | publicado, 0.1.0 (beta) | Bytes aleatórios seguros e tokens (hex e urlsafe) sobre `random.secure_bytes` | `pacotes/random/` | `bash pacotes/random/tests/run.sh` |
| `texto-unicode` | publicado, 0.1.0 (beta) | Validação UTF-8, contagem de code points e grafemas simples, e codificação de code points | `pacotes/texto-unicode/` | `bash pacotes/texto-unicode/tests/run.sh` |
| `multipart` | publicado, 0.1.0 (beta) | Parser de `multipart/form-data` sobre bytes, com limites por parte e total | `pacotes/multipart/` | `bash pacotes/multipart/tests/run.sh` |
| `tabela` | publicado, 0.1.0 (beta) | Impressão de tabelas alinhadas no terminal, com grade ASCII | `pacotes/tabela/` | `bash pacotes/tabela/tests/run.sh` |
| `yaml` | publicado, 0.1.0 (beta) | Subconjunto de YAML: mapas por indentação, listas, escalares e comentários | `pacotes/yaml/` | `bash pacotes/yaml/tests/run.sh` |
| `env` | publicado, 0.1.0 (beta) | Carrega `.env` com precedência para variável do sistema, com interpolação `${NOME}` opcional | `pacotes/env/` | `bash pacotes/env/tests/run.sh` |
| `estatistica` | publicado, 0.1.0 (beta) | Resumos numéricos para listas de `f64`: média, variância, desvio padrão, mediana e percentis | `pacotes/estatistica/` | `bash pacotes/estatistica/tests/run.sh` |
| `diff` | publicado, 0.1.0 (beta) | Diferença entre textos e linhas pelo algoritmo de Myers | `pacotes/diff/` | `bash pacotes/diff/tests/run.sh` |
| `msgpack` | publicado, 0.1.0 (beta) | Serialização binária MessagePack: nil, bool, inteiros, float64, string, binário, array e map | `pacotes/msgpack/` | `bash pacotes/msgpack/tests/run.sh` |
| `tar` | publicado, 0.1.0 (beta) | Leitura e escrita de arquivos tar (ustar) sobre memória crua, sem gzip | `pacotes/tar/` | `bash pacotes/tar/tests/run.sh` |
| `sqlite` | publicado, 0.1.0 (beta) | Cliente sqlite para uso local e testes, com parâmetros vinculados | `pacotes/sqlite/` | `bash pacotes/sqlite/tests/run.sh` |
| `static` | publicado, 0.1.0 (beta) | Resolve arquivo de uma pasta para resposta HTTP (status, Content-Type, ETag, Cache-Control) | `pacotes/static/` | `bash pacotes/static/tests/run.sh` |
| `http-cliente` | publicado, 0.1.0 (beta) | Cliente HTTP/1.1 para `http://` (sem TLS), com GET e POST | `pacotes/http-cliente/` | `bash pacotes/http-cliente/tests/run.sh` |
| `json` | publicado, 0.1.0 (beta) | JSON com linha e coluna nos erros de parse e leitura de campo com validação de tipo, sobre a stdlib `json.ofs` | `pacotes/json/` | `bash pacotes/json/tests/run.sh` |
| `cor-terminal` | publicado, 0.1.0 (beta) | Sequências ANSI de estilo e cor para terminal (negrito, sublinhado, 256 cores, reset), com modo ligado/desligado definido pelo chamador | `pacotes/cor-terminal/` | `bash pacotes/cor-terminal/tests/run.sh` |
| `bench` | publicado, 0.1.0 (beta) | Mede a duracao de uma execucao de funcao em ms (chrono.mono_ms) | `pacotes/bench/` | `bash pacotes/bench/tests/run.sh` |
| `colecoes` | publicado, 0.1.0 (beta) | Fila FIFO, pilha LIFO e conjunto para stone e obsidian | `pacotes/colecoes/` | `bash pacotes/colecoes/tests/run.sh` |
| `cookies-assinados` | publicado, 0.1.0 (beta) | Cookie valor.assinatura com HMAC-SHA256 (hex) e comparacao em tempo constante; chave vem do chamador | `pacotes/cookies-assinados/` | `bash pacotes/cookies-assinados/tests/run.sh` |
| `frontmatter` | publicado, 0.1.0 (beta) | Separa o bloco inicial "---" (metadados YAML) do corpo Markdown, devolvendo metadados e corpo | `pacotes/frontmatter/` | `bash pacotes/frontmatter/tests/run.sh` |
| `https-cliente` | publicado, 0.1.0 (beta) | Cliente HTTPS/1.1 com OpenSSL do sistema (GET e POST), estende http-cliente | `pacotes/https-cliente/` | `bash pacotes/https-cliente/tests/run.sh` |
| `json-resposta` | publicado, 0.1.0 (beta) | Extrai o primeiro objeto/array JSON valido de um texto livre (cerca ```json, prosa), com erro e posicao quando nao ha JSON valido | `pacotes/json-resposta/` | `bash pacotes/json-resposta/tests/run.sh` |
| `link-codigo` | publicado, 0.1.0 (beta) | Codifica programa-fonte em fragmento de URL (zlib + base64url) e decodifica de volta | `pacotes/link-codigo/` | `bash pacotes/link-codigo/tests/run.sh` |
| `patch` | publicado, 0.1.0 (beta) | Aplica um diff unificado a um texto (inverso de diff), sem fuzzy matching; recusa texto com byte nulo quando a entrada chega com comprimento (limite em README) | `pacotes/patch/` | `bash pacotes/patch/tests/run.sh` |
| `progresso` | publicado, 0.1.0 (beta) | Barra de progresso, percentual e spinner para saida de terminal; animacao so com tty informado pelo chamador | `pacotes/progresso/` | `bash pacotes/progresso/tests/run.sh` |
| `schema` | publicado, 0.1.0 (beta) | Validacao declarativa de estruturas achatadas (tipos, obrigatorios, opcionais, listas) com erro por caminho | `pacotes/schema/` | `bash pacotes/schema/tests/run.sh` |
| `senha` | publicado, 0.1.0 (beta) | PBKDF2-HMAC-SHA256 (RFC 8018) para derivar e verificar senhas, com comparacao em tempo constante | `pacotes/senha/` | `bash pacotes/senha/tests/run.sh` |
| `sse` | publicado, 0.1.0 (beta) | Leitura e escrita de frames Server-Sent Events (data, event, id, retry, comentarios) | `pacotes/sse/` | `bash pacotes/sse/tests/run.sh` |
| `tokens` | publicado, 0.1.0 (beta) | Estimativa aproximada de tokens (ceil(code_points / 4)) e truncamento em fronteira de code point. Nao e o tokenizador de nenhum modelo | `pacotes/tokens/` | `bash pacotes/tokens/tests/run.sh` |
| `vetores` | publicado, 0.1.0 (beta) | Produto escalar, norma, similaridade cosseno e top-k sobre listas de f64 para stone | `pacotes/vetores/` | `bash pacotes/vetores/tests/run.sh` |
| `arvore-ordenada` | publicado, 0.1.0 (beta) | Mapa ordenado por chave (texto) em memória, sobre árvore AVL. Sem persistência | `pacotes/arvore-ordenada/` | `bash pacotes/arvore-ordenada/tests/run.sh` |
| `cors` | publicado, 0.1.0 (beta) | Cabeçalhos CORS de uma resposta HTTP, dada a política do chamador. Função pura, não é middleware | `pacotes/cors/` | `bash pacotes/cors/tests/run.sh` |
| `csrf` | publicado, 0.1.0 (beta) | Token CSRF para formulários, sem estado no servidor (`valor.assinatura`, HMAC-SHA256) | `pacotes/csrf/` | `bash pacotes/csrf/tests/run.sh` |
| `grafo` | publicado, 0.1.0 (beta) | Grafo dirigido com vértices nomeados e arestas com peso: BFS, DFS, Dijkstra e ordenação topológica | `pacotes/grafo/` | `bash pacotes/grafo/tests/run.sh` |
| `i18n` | publicado, 0.1.0 (beta) | Catálogo de mensagens por idioma, com interpolação `{nome}`, plural simples e formato de número | `pacotes/i18n/` | `bash pacotes/i18n/tests/run.sh` |
| `kv-arquivo` | publicado, 0.1.0 (beta) | Armazenamento chave-valor em um arquivo de log com registros anexados | `pacotes/kv-arquivo/` | `bash pacotes/kv-arquivo/tests/run.sh` |
| `proptest` | publicado, 0.1.0 (beta) | Testes baseados em propriedades: roda N vezes com entradas geradas e encolhe o contra-exemplo na falha | `pacotes/proptest/` | `bash pacotes/proptest/tests/run.sh` |
| `totp` | publicado, 0.1.0 (beta) | Códigos de uso único baseados em tempo (RFC 6238) com HMAC-SHA256, e base32 (RFC 4648) | `pacotes/totp/` | `bash pacotes/totp/tests/run.sh` |
| `xml` | publicado, 0.1.0 (beta) | Parser XML mínimo e escrita de árvore com escape | `pacotes/xml/` | `bash pacotes/xml/tests/run.sh` |
| `zip` | publicado, 0.1.0 (beta) | Leitura de arquivo zip sobre bytes: lista as entradas e extrai uma, conferindo CRC-32 | `pacotes/zip/` | `bash pacotes/zip/tests/run.sh` |
| `arquivo-atomico` | publicado, 0.1.0 (beta) | Gravação atômica de arquivo: temporário no mesmo diretório e renomeação, com validação do destino | `pacotes/arquivo-atomico/` | `bash pacotes/arquivo-atomico/tests/run.sh` |
| `base32` | publicado, 0.1.0 (beta) | Base32 (RFC 4648) com e sem padding e a variante Extended Hex, com decodificação canônica estrita | `pacotes/base32/` | `bash pacotes/base32/tests/run.sh` |
| `binario` | publicado, 0.1.0 (beta) | Leitura e escrita de inteiros e bytes em buffers crus, com endianness, offset e verificação de limites | `pacotes/binario/` | `bash pacotes/binario/tests/run.sh` |
| `cache-http` | publicado, 0.1.0 (beta) | Interpreta Cache-Control, Expires, ETag e Last-Modified e calcula validade (RFC 9111) | `pacotes/cache-http/` | `bash pacotes/cache-http/tests/run.sh` |
| `decimal` | publicado, 0.1.0 (beta) | Decimal de escala fixa (inteiro com escala) para valores monetários, sem `float` | `pacotes/decimal/` | `bash pacotes/decimal/tests/run.sh` |
| `ed25519` | publicado, 0.1.0 (beta) | Assinaturas Ed25519 (RFC 8032) sobre OpenSSL do sistema: gerar chaves, assinar e verificar com vetores oficiais | `pacotes/ed25519/` | `bash pacotes/ed25519/tests/run.sh` |
| `entrada-terminal` | publicado, 0.1.0 (beta) | Perguntas, confirmações, seleção de opções e leitura de senha (que recusa sem controle de eco) no terminal | `pacotes/entrada-terminal/` | `bash pacotes/entrada-terminal/tests/run.sh` |
| `etl` | publicado, 0.1.0 (beta) | Pipeline de extração, transformação e carga em etapas declaradas: csv, filtra, renomeia, json e sqlite | `pacotes/etl/` | `bash pacotes/etl/tests/run.sh` |
| `eventos` | publicado, 0.1.0 (beta) | Assinatura e emissão de eventos por tópico, síncrono | `pacotes/eventos/` | `bash pacotes/eventos/tests/run.sh` |
| `fila-trabalhos` | publicado, 0.1.0 (beta) | Fila de trabalhos em memória com trabalhadores, tentativas (retry) e agendamento (cron) | `pacotes/fila-trabalhos/` | `bash pacotes/fila-trabalhos/tests/run.sh` |
| `fixtures` | publicado, 0.1.0 (beta) | Carrega dados de teste (texto e bytes) de uma pasta padrão, com conferência de existência | `pacotes/fixtures/` | `bash pacotes/fixtures/tests/run.sh` |
| `form-urlencoded` | publicado, 0.1.0 (beta) | application/x-www-form-urlencoded (WHATWG): codifica e decodifica com chaves repetidas, espaço como + e %XX | `pacotes/form-urlencoded/` | `bash pacotes/form-urlencoded/tests/run.sh` |
| `fs-walk` | publicado, 0.1.0 (beta) | Percorre diretórios recursivamente com filtros de inclusão e exclusão (glob), listando arquivos, pastas e tamanho | `pacotes/fs-walk/` | `bash pacotes/fs-walk/tests/run.sh` |
| `hkdf` | publicado, 0.1.0 (beta) | Derivação de chaves HKDF (RFC 5869) com HMAC-SHA-256: extract e expand, saída em hex | `pacotes/hkdf/` | `bash pacotes/hkdf/tests/run.sh` |
| `ip-rede` | publicado, 0.1.0 (beta) | Valida e normaliza IPv4/IPv6, parse de CIDR e pertencimento a rede (RFC 791/4291/4632) | `pacotes/ip-rede/` | `bash pacotes/ip-rede/tests/run.sh` |
| `json-resposta` | publicado, 0.1.0 (beta) | Extrai o primeiro objeto ou array JSON válido de um texto livre (cerca ```json, prosa), com erro e posição quando não há JSON válido | `pacotes/json-resposta/` | `bash pacotes/json-resposta/tests/run.sh` |
| `jsonl` | publicado, 0.1.0 (beta) | JSON Lines: leitura e escrita com o número da linha no erro de parse | `pacotes/jsonl/` | `bash pacotes/jsonl/tests/run.sh` |
| `maquina-estados` | publicado, 0.1.0 (beta) | Máquina de estados com tabela de transições; recusa transição inválida sem mudar de estado | `pacotes/maquina-estados/` | `bash pacotes/maquina-estados/tests/run.sh` |
| `mime-tipos` | publicado, 0.1.0 (beta) | Tipos MIME por extensão, extensões por tipo, texto/binário e validação estrutural (RFC 6838) | `pacotes/mime-tipos/` | `bash pacotes/mime-tipos/tests/run.sh` |
| `mqtt` | publicado, 0.1.0 (beta) | Cliente MQTT 3.1.1 sobre TCP (QoS 0, sem TLS): CONNECT, PUBLISH, SUBSCRIBE, PINGREQ e DISCONNECT | `pacotes/mqtt/` | `bash pacotes/mqtt/tests/run.sh` |
| `negociacao-http` | publicado, 0.1.0 (beta) | Interpreta Accept, Accept-Language e Accept-Encoding com pesos q (RFC 9110) | `pacotes/negociacao-http/` | `bash pacotes/negociacao-http/tests/run.sh` |
| `normalizacao-unicode` | publicado, 0.1.0 (beta) | Normalização Unicode NFC, NFD, NFKC e NFKD (UAX #15) com tabelas embutidas (Unicode 15.0.0) | `pacotes/normalizacao-unicode/` | `bash pacotes/normalizacao-unicode/tests/run.sh` |
| `pdf` | publicado, 0.1.0 (beta) | Geração de PDF 1.4 (subconjunto): páginas, texto, linhas, retângulos, fontes padrão e xref com offsets corretos | `pacotes/pdf/` | `bash pacotes/pdf/tests/run.sh` |
| `qrcode` | publicado, 0.1.0 (beta) | Geração de QR Code (ISO/IEC 18004) em modo byte, níveis L/M/Q/H, versões 1 a 10, com matriz, ASCII e SVG | `pacotes/qrcode/` | `bash pacotes/qrcode/tests/run.sh` |
| `smtp-cliente` | publicado, 0.1.0 (beta) | Cliente SMTP (RFC 5321) com STARTTLS (RFC 3207) sobre OpenSSL e AUTH LOGIN/PLAIN (RFC 4954); credenciais só dentro de TLS | `pacotes/smtp-cliente/` | `bash pacotes/smtp-cliente/tests/run.sh` |
| `snapshot` | publicado, 0.1.0 (beta) | Testes de snapshot com arquivo de referência: comparação com diff na falha e atualização apenas explícita | `pacotes/snapshot/` | `bash pacotes/snapshot/tests/run.sh` |
| `temporario` | publicado, 0.1.0 (beta) | Arquivos e diretórios temporários com nomes únicos (entropia) e remoção restrita ao próprio escopo | `pacotes/temporario/` | `bash pacotes/temporario/tests/run.sh` |
| `trie` | publicado, 0.1.0 (beta) | Árvore de prefixos para busca exata e autocomplete por prefixo | `pacotes/trie/` | `bash pacotes/trie/tests/run.sh` |
| `aead` | não publicado, 0.1.0 (beta) | Cifra autenticada sobre o OpenSSL do sistema: ChaCha20-Poly1305 (RFC 8439) e AES-256-GCM | `pacotes/aead/` | `bash pacotes/aead/tests/run.sh` |
| `ascii85` | não publicado, 0.1.0 (beta) | Codificação Ascii85 da Adobe, usada em PDF e PostScript, e Z85, do ZeroMQ | `pacotes/ascii85/` | `bash pacotes/ascii85/tests/run.sh` |
| `atores` | não publicado, 0.1.0 (beta) | Atores com estado próprio que conversam só por mensagens, com resposta, reinício depois de falha e registro das mensagens perdidas | `pacotes/atores/` | `bash pacotes/atores/tests/run.sh` |
| `automacao-cli` | não publicado, 0.1.0 (beta) | Executa tarefas de projeto descritas em `tarefas.toml`, na ordem das dependências, e pula o que já está em dia | `pacotes/automacao-cli/` | `bash pacotes/automacao-cli/tests/run.sh` |
| `base58` | não publicado, 0.1.0 (beta) | Codificação Base58 (alfabeto do Bitcoin) e Base58Check, que acrescenta 4 bytes de SHA-256 duplo para detectar erro de digitação | `pacotes/base58/` | `bash pacotes/base58/tests/run.sh` |
| `bigint` | não publicado, 0.1.0 (beta) | Inteiros de precisão arbitrária com sinal, em OFS puro | `pacotes/bigint/` | `bash pacotes/bigint/tests/run.sh` |
| `blake2` | não publicado, 0.1.0 (beta) | Hash BLAKE2b e BLAKE2s (RFC 7693) em OFS puro, com tamanho de saída variável e chave opcional (MAC) | `pacotes/blake2/` | `bash pacotes/blake2/tests/run.sh` |
| `bloom` | não publicado, 0.1.0 (beta) | Filtro de Bloom para textos | `pacotes/bloom/` | `bash pacotes/bloom/tests/run.sh` |
| `busca-binaria` | não publicado, 0.1.0 (beta) | Busca binária genérica em listas ordenadas: limite inferior e superior, ocorrência exata, faixa de iguais, inserção ordenada e busca do primeiro inteiro que satisfaz um predicado | `pacotes/busca-binaria/` | `bash pacotes/busca-binaria/tests/run.sh` |
| `busca-texto` | não publicado, 0.1.0 (beta) | Índice invertido em memória com ordenação por relevância BM25 | `pacotes/busca-texto/` | `bash pacotes/busca-texto/tests/run.sh` |
| `caminho-minimo` | não publicado, 0.1.0 (beta) | Caminho de menor custo com fila de prioridade, Dijkstra e A*, sobre o `Grafo` do pacote `grafo` | `pacotes/caminho-minimo/` | `bash pacotes/caminho-minimo/tests/run.sh` |
| `chacha20` | não publicado, 0.1.0 (beta) | As duas peças da RFC 8439 separadas, para implementar protocolos que as combinam de outro jeito: a cifra de fluxo ChaCha20 e o autenticador Poly1305, ambos do OpenSSL do sistema. **Para proteger dados, use o pacote `aead`.** | `pacotes/chacha20/` | `bash pacotes/chacha20/tests/run.sh` |
| `circuit-breaker` | não publicado, 0.1.0 (beta) | Disjuntor para chamadas a serviços externos: depois de algumas falhas seguidas para de chamar, espera e testa de novo | `pacotes/circuit-breaker/` | `bash pacotes/circuit-breaker/tests/run.sh` |
| `complexos` | não publicado, 0.1.0 (beta) | Números complexos em ponto flutuante: aritmética, forma polar, exponencial, logaritmo, raiz, potência inteira e raízes da equação do segundo grau | `pacotes/complexos/` | `bash pacotes/complexos/tests/run.sh` |
| `crc` | não publicado, 0.1.0 (beta) | Somas cíclicas CRC-8, CRC-16 e CRC-32 em doze configurações conhecidas, com cálculo em partes e parâmetros próprios (modelo Rocksoft) | `pacotes/crc/` | `bash pacotes/crc/tests/run.sh` |
| `dados-orientado` | não publicado, 0.1.0 (beta) | Entidades, componentes e sistemas (ECS): os dados ficam em colunas, uma por tipo de componente, e as consultas percorrem só as entidades que têm o que foi pedido | `pacotes/dados-orientado/` | `bash pacotes/dados-orientado/tests/run.sh` |
| `data-hora-fuso` | não publicado, 0.1.0 (beta) | Converte entre UTC e a hora local de qualquer fuso IANA, com horário de verão e mudanças históricas, lendo o `tzdata` do sistema | `pacotes/data-hora-fuso/` | `bash pacotes/data-hora-fuso/tests/run.sh` |
| `declarativo-regras` | não publicado, 0.1.0 (beta) | Regras de negócio escritas em texto, fora do código: `regra "nome" prioridade 10: se condição entao fato = valor` | `pacotes/declarativo-regras/` | `bash pacotes/declarativo-regras/tests/run.sh` |
| `diff-binario` | não publicado, 0.1.0 (beta) | Gera e aplica remendos binários: a nova versão é descrita como cópias de trechos da antiga mais o que é novo | `pacotes/diff-binario/` | `bash pacotes/diff-binario/tests/run.sh` |
| `docs-br` | não publicado, 0.1.0 (beta) | Validação, cálculo de dígitos verificadores e máscaras de CPF, CNPJ e CEP | `pacotes/docs-br/` | `bash pacotes/docs-br/tests/run.sh` |
| `feed` | não publicado, 0.1.0 (beta) | Lê e escreve RSS 2.0 e Atom 1.0 usando a mesma estrutura para os dois | `pacotes/feed/` | `bash pacotes/feed/tests/run.sh` |
| `feriados-br` | não publicado, 0.1.0 (beta) | Feriados nacionais do Brasil, datas móveis ligadas à Páscoa e cálculo de dias úteis, com espaço para feriados estaduais e municipais | `pacotes/feriados-br/` | `bash pacotes/feriados-br/tests/run.sh` |
| `flags` | não publicado, 0.1.0 (beta) | Liga e desliga funcionalidades por nome: para todos, para chaves escolhidas ou para uma porcentagem estável delas | `pacotes/flags/` | `bash pacotes/flags/tests/run.sh` |
| `fracoes` | não publicado, 0.1.0 (beta) | Números racionais exatos (`num/den`) sobre inteiros de 64 bits, sempre reduzidos e com denominador positivo | `pacotes/fracoes/` | `bash pacotes/fracoes/tests/run.sh` |
| `funcional` | não publicado, 0.1.0 (beta) | Funções de ordem superior para `Array<T>` de qualquer tipo: mapear, filtrar, reduzir, agrupar, combinar, além de compor funções, fixar argumentos e guardar resultados | `pacotes/funcional/` | `bash pacotes/funcional/tests/run.sh` |
| `fuzz` | não publicado, 0.1.0 (beta) | Gera entradas de texto por mudanças ao acaso em exemplos válidos, procura uma que quebre a função testada e a encolhe | `pacotes/fuzz/` | `bash pacotes/fuzz/tests/run.sh` |
| `genericos` | não publicado, 0.1.0 (beta) | Tipos de uso geral para qualquer `T`: valor opcional, resultado com erro, par, fila de duas pontas, fila de prioridade e conjunto | `pacotes/genericos/` | `bash pacotes/genericos/tests/run.sh` |
| `html-sanitizar` | não publicado, 0.1.0 (beta) | Limpa HTML escrito por terceiros | `pacotes/html-sanitizar/` | `bash pacotes/html-sanitizar/tests/run.sh` |
| `iban` | não publicado, 0.1.0 (beta) | Validação, montagem e formatação de IBAN (ISO 13616), com tabela de tamanhos por país e conferência mod 97 | `pacotes/iban/` | `bash pacotes/iban/tests/run.sh` |
| `ical` | não publicado, 0.1.0 (beta) | Lê e escreve calendários `.ics` (RFC 5545): eventos com hora, com fuso ou de dia inteiro, alarmes, exceções e recorrências | `pacotes/ical/` | `bash pacotes/ical/tests/run.sh` |
| `id-curto` | não publicado, 0.1.0 (beta) | Identificadores curtos para URL: aleatórios, com a fonte do sistema e sem viés, ou a partir de inteiros em Base62 | `pacotes/id-curto/` | `bash pacotes/id-curto/tests/run.sh` |
| `imagem-png` | não publicado, 0.1.0 (beta) | Lê e escreve imagens PNG sobre os pacotes `compressao` e `crc` | `pacotes/imagem-png/` | `bash pacotes/imagem-png/tests/run.sh` |
| `imutavel` | não publicado, 0.1.0 (beta) | Lista e mapa que nunca mudam: cada alteração devolve uma versão nova em O(log n), e as versões antigas continuam válidas | `pacotes/imutavel/` | `bash pacotes/imutavel/tests/run.sh` |
| `logica` | não publicado, 0.1.0 (beta) | Programação em lógica dentro do OFS: você declara fatos e regras em sintaxe parecida com a do Prolog e faz consultas | `pacotes/logica/` | `bash pacotes/logica/tests/run.sh` |
| `luhn` | não publicado, 0.1.0 (beta) | Algoritmo de Luhn (ISO/IEC 7812-1): validação, dígito verificador, IMEI e ocultação do número para exibição | `pacotes/luhn/` | `bash pacotes/luhn/tests/run.sh` |
| `matriz` | não publicado, 0.1.0 (beta) | Álgebra linear densa em ponto flutuante: soma, produto, transposta, determinante, inversa e solução de sistemas lineares por Gauss-Jordan com pivô parcial | `pacotes/matriz/` | `bash pacotes/matriz/tests/run.sh` |
| `metricas` | não publicado, 0.1.0 (beta) | Contadores, medidores e histogramas com rótulos, na saída em texto que o Prometheus lê | `pacotes/metricas/` | `bash pacotes/metricas/tests/run.sh` |
| `migra-cli` | não publicado, 0.1.0 (beta) | Aplica, em ordem, os arquivos `001_nome.sql` de uma pasta num banco SQLite | `pacotes/migra-cli/` | `bash pacotes/migra-cli/tests/run.sh` |
| `mock` | não publicado, 0.1.0 (beta) | Dublês para testes: respondem o que o teste mandou, em qualquer ordem ou por argumento, lançam erros e anotam cada chamada para conferir depois | `pacotes/mock/` | `bash pacotes/mock/tests/run.sh` |
| `moeda` | não publicado, 0.1.0 (beta) | Valores em reais sobre o pacote `decimal`, sem ponto flutuante: formatação e leitura no padrão brasileiro, arredondamento, percentual e rateio em parcelas | `pacotes/moeda/` | `bash pacotes/moeda/tests/run.sh` |
| `numero-extenso` | não publicado, 0.1.0 (beta) | Números por extenso em português do Brasil: cardinais (com gênero), ordinais e valores em reais | `pacotes/numero-extenso/` | `bash pacotes/numero-extenso/tests/run.sh` |
| `numeros-romanos` | não publicado, 0.1.0 (beta) | Conversão entre inteiros (1 a 3999) e algarismos romanos, com validação da forma canônica | `pacotes/numeros-romanos/` | `bash pacotes/numeros-romanos/tests/run.sh` |
| `observa-arquivos` | não publicado, 0.1.0 (beta) | Lê a data de modificação, o tamanho e o tipo de um arquivo, e avisa o que foi criado, mudado ou apagado numa pasta | `pacotes/observa-arquivos/` | `bash pacotes/observa-arquivos/tests/run.sh` |
| `ofsweb-app` | não publicado, 0.1.0 (beta) | Base para aplicações web de páginas sobre o `ofsweb`: moldura HTML comum, menu, avisos, formulários com token CSRF e validação, páginas privadas, login e páginas de erro | `pacotes/ofsweb-app/` | `bash pacotes/ofsweb-app/tests/run.sh` |
| `ofx` | não publicado, 0.1.0 (beta) | Leitor de extratos OFX, nas versões 1.x (SGML, com tags sem fechamento) e 2.x (XML) | `pacotes/ofx/` | `bash pacotes/ofx/tests/run.sh` |
| `ordenacao` | não publicado, 0.1.0 (beta) | Algoritmos de ordenação genéricos, no lugar, com comparador do chamador | `pacotes/ordenacao/` | `bash pacotes/ordenacao/tests/run.sh` |
| `orm-leve` | não publicado, 0.1.0 (beta) | Descreva a tabela num modelo e grave, busque e apague registros sem escrever SQL | `pacotes/orm-leve/` | `bash pacotes/orm-leve/tests/run.sh` |
| `plural-pt` | não publicado, 0.1.0 (beta) | Plural e singular de substantivos e adjetivos do português, por regras e uma lista de exceções, e contagem com a forma certa ("1 item", "3 itens") | `pacotes/plural-pt/` | `bash pacotes/plural-pt/tests/run.sh` |
| `pool-conexoes` | não publicado, 0.1.0 (beta) | Pool genérico de conexões, ou de qualquer recurso caro de abrir, com limite, espera, teste antes do uso e descarte das ociosas | `pacotes/pool-conexoes/` | `bash pacotes/pool-conexoes/tests/run.sh` |
| `postgres` | não publicado, 0.1.0 (beta) | Cliente do PostgreSQL escrito em OFS, sem `libpq`: fala o protocolo de rede 3.0 | `pacotes/postgres/` | `bash pacotes/postgres/tests/run.sh` |
| `radical-pt` | não publicado, 0.1.0 (beta) | Reduz palavras do português a um radical, pelo algoritmo publicado do projeto Snowball | `pacotes/radical-pt/` | `bash pacotes/radical-pt/tests/run.sh` |
| `rastreio` | não publicado, 0.1.0 (beta) | Lê e escreve os cabeçalhos `traceparent` e `tracestate` do W3C Trace Context, para ligar os registros de um pedido que passa por vários serviços | `pacotes/rastreio/` | `bash pacotes/rastreio/tests/run.sh` |
| `reativo` | não publicado, 0.1.0 (beta) | Fontes, valores derivados e observadores, como numa planilha: mudar uma fonte recalcula só o que depende dela, uma vez e na ordem certa | `pacotes/reativo/` | `bash pacotes/reativo/tests/run.sh` |
| `robots` | não publicado, 0.1.0 (beta) | Leitor de `robots.txt` segundo a RFC 9309: escolhe o grupo do agente, aplica a regra mais longa e entende `*` e `$` | `pacotes/robots/` | `bash pacotes/robots/tests/run.sh` |
| `sequencia-hash` | não publicado, 0.1.0 (beta) | Hash rolante de Rabin-Karp: busca de vários padrões em uma passada por tamanho, maior trecho repetido e maior trecho comum entre dois textos | `pacotes/sequencia-hash/` | `bash pacotes/sequencia-hash/tests/run.sh` |
| `sitemap` | não publicado, 0.1.0 (beta) | Gera `sitemap.xml` e índices de sitemaps no protocolo sitemaps.org, recusando URLs, datas e quantidades fora da regra | `pacotes/sitemap/` | `bash pacotes/sitemap/tests/run.sh` |
| `sql-construtor` | não publicado, 0.1.0 (beta) | Monta comandos SQL com os valores sempre em parâmetros, nunca dentro do texto | `pacotes/sql-construtor/` | `bash pacotes/sql-construtor/tests/run.sh` |
| `ssg` | não publicado, 0.1.0 (beta) | Gera um site estático a partir de arquivos Markdown: modelos HTML, lista por data, etiquetas, arquivos estáticos, `feed.xml` e `sitemap.xml` | `pacotes/ssg/` | `bash pacotes/ssg/tests/run.sh` |
| `tempo-relativo` | não publicado, 0.1.0 (beta) | Descreve instantes e durações em português: "há 3 minutos", "em 2 dias", "ontem", "1 h 30 min" | `pacotes/tempo-relativo/` | `bash pacotes/tempo-relativo/tests/run.sh` |
| `testes-bdd` | não publicado, 0.1.0 (beta) | Roda cenários de teste escritos em português, no estilo Gherkin: `Funcionalidade`, `Contexto`, `Cenário`, `Esquema do Cenário` com `Exemplos`, tabelas, textos longos e etiquetas | `pacotes/testes-bdd/` | `bash pacotes/testes-bdd/tests/run.sh` |
| `tokenizador` | não publicado, 0.1.0 (beta) | Divide texto UTF-8 em palavras, números, URLs, e-mails e pontuação, com a posição de cada pedaço | `pacotes/tokenizador/` | `bash pacotes/tokenizador/tests/run.sh` |
| `ulid` | não publicado, 0.1.0 (beta) | Identificadores ULID: 26 caracteres, ordenáveis por data de criação, com 48 bits de milissegundos e 80 bits aleatórios do sistema | `pacotes/ulid/` | `bash pacotes/ulid/tests/run.sh` |
| `unidades` | não publicado, 0.1.0 (beta) | Conversão entre unidades de medida da mesma dimensão, com erro claro quando as dimensões não batem | `pacotes/unidades/` | `bash pacotes/unidades/tests/run.sh` |
| `vcard` | não publicado, 0.1.0 (beta) | Lê contatos vCard 3.0 e 4.0 e escreve em 3.0, o formato mais aceito por celulares e agendas | `pacotes/vcard/` | `bash pacotes/vcard/tests/run.sh` |
| `x25519` | não publicado, 0.1.0 (beta) | Troca de chaves X25519 (RFC 7748) sobre o OpenSSL do sistema: gera pares e calcula o segredo compartilhado | `pacotes/x25519/` | `bash pacotes/x25519/tests/run.sh` |

Rodar tudo: `bash tests/run_all.sh`. Os testes de `websocket` e `redis` abrem portas fixas em 127.0.0.1;
se alguma estiver ocupada, o teste correspondente falha.

`compressao` está publicado no registro (0.1.0) com licença Apache 2.0. O DEFLATE foi portado do MOON, e o autor do MOON autorizou a licença Apache 2.0 na PR #1 do repositório (fechada, com o texto do autor). Ver `NOTICE`.
Os 65 pacotes marcados como "não publicado" ainda não estão no `registry.json`: aguardam revisão e release assinada, e ficam listados em `catalogo/nao-registrados.json`.
Defeitos conhecidos do `ofs` 3.0.27 que afetam as bibliotecas, com contornos: [`docs/DEFEITOS-OFS-3.0.27.md`](docs/DEFEITOS-OFS-3.0.27.md).
`websocket` e `redis` declaram `ofsweb` em `[deps]`, então `ofs quarry add` instala as duas dependências juntas.

## Usar com o Quarry

Este repositório é o registro padrão do Quarry. Para instalar um pacote de dentro de um projeto:

```bash
ofs quarry add regex
```

O Quarry confere a assinatura do `registry.json` e dos pacotes. O registro antigo continua disponível com `--registry ofs-core`.

O `ofs quarry` precisa de um fonte do OFS (`ofs/tools/quarry.ofs`). Nesta máquina ele está ligado em `~/.local/lib/ofs/src`. A raiz de confiança é `keys/allowed_signers` deste repositório; `~/.config/ofs/allowed_signers` é só uma cópia local dela.

Os pacotes são assinados (`ssh-keygen -Y sign -n ofs-quarry`). A chave pública está em `keys/allowed_signers`.
A cópia do Quarry usada aqui está em `tools/quarry/` (ver lá a origem, o `OFS_SOURCE` e a licença).

## Desenvolver o catálogo localmente

Na raiz do repositório, inicie um servidor estático:

```bash
python3 -m http.server 8000
```

Abra `http://127.0.0.1:8000/catalogo/`. O servidor local é necessário porque o catálogo lê `registry.json` e `status.json` com `fetch`; abrir `catalogo/index.html` diretamente como `file://` bloqueia essas requisições no navegador.

Cada envio à `main` gera a referência das bibliotecas com `ofs doc` e
publica `catalogo/documentacao.json` junto com o site. Para ativar a
publicação, selecione **GitHub Actions** em **Settings → Pages → Source**.
Na prévia local, gere a referência quando quiser com
`python3 tools/gera_docs.py` e o OFS instalado.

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

1. Confira antes se a função já existe. A lista `docs/IDEIAS-BIBLIOTECAS.md` mostra as ideias em aberto e o que já existe.
2. Proponha o pacote pelo repositório, com nome, o que ele faz, dependências previstas e licença.
3. Crie `pacotes/<nome>/` seguindo "Publicar um pacote novo" acima.
4. Para a release e o registro, siga `docs/PROCESSO-DE-RELEASE.md`.

## Licença

Apache 2.0. Veja `LICENSE` e `NOTICE`.
