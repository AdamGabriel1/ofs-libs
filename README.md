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
| `ofsweb` | publicado, 0.1.0 (beta) | Microframework HTTP para OFS | `pacotes/ofsweb/` | `bash pacotes/ofsweb/tests/run.sh` |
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
| `pix` | publicado, 0.1.0 (beta) | Codigo copia e cola do Pix (BR Code): gera, le, confere e desenha o QR Code | `pacotes/pix/` | `bash pacotes/pix/tests/run.sh` |
| `boleto` | publicado, 0.1.0 (beta) | Linha digitavel e codigo de barras de boletos bancarios e de arrecadacao, com vencimento e valor | `pacotes/boleto/` | `bash pacotes/boleto/tests/run.sh` |
| `nfe` | publicado, 0.1.0 (beta) | Chave de acesso de NF-e, NFC-e e CT-e e leitura dos dados principais do XML da NF-e | `pacotes/nfe/` | `bash pacotes/nfe/tests/run.sh` |
| `codigo-barras` | publicado, 0.1.0 (beta) | Gera EAN-13, EAN-8, Code 128 e ITF (boleto) em SVG ou PNG | `pacotes/codigo-barras/` | `bash pacotes/codigo-barras/tests/run.sh` |
| `jsonrpc` | publicado, 0.1.0 (beta) | Servidor e cliente JSON-RPC 2.0, com lotes e transporte por entrada e saida padrao (MCP e LSP) | `pacotes/jsonrpc/` | `bash pacotes/jsonrpc/tests/run.sh` |
| `openapi` | publicado, 0.1.0 (beta) | Gera a descricao OpenAPI 3.1 a partir das rotas do ofsweb e dos esquemas do pacote schema | `pacotes/openapi/` | `bash pacotes/openapi/tests/run.sh` |
| `oauth2` | publicado, 0.1.0 (beta) | Login com conta de terceiros por OAuth 2.0 (authorization code com PKCE) e renovacao de token | `pacotes/oauth2/` | `bash pacotes/oauth2/tests/run.sh` |
| `webhook` | publicado, 0.1.0 (beta) | Assinatura e verificacao de webhooks no padrao Standard Webhooks, com janela contra repeticao | `pacotes/webhook/` | `bash pacotes/webhook/tests/run.sh` |
| `s3` | publicado, 0.1.0 (beta) | Cliente de armazenamento compativel com S3 (AWS, MinIO, R2): envia, baixa, apaga, lista e assina URLs | `pacotes/s3/` | `bash pacotes/s3/tests/run.sh` |
| `postgres` | publicado, 0.1.0 (beta) | Cliente PostgreSQL pelo protocolo de rede 3.0: consultas com parametros, transacoes, SCRAM e MD5 | `pacotes/postgres/` | `bash pacotes/postgres/tests/run.sh` |
| `json-pointer` | publicado, 0.1.0 (beta) | JSON Pointer (RFC 6901) e JSON Patch (RFC 6902) sobre os nos da stdlib json | `pacotes/json-pointer/` | `bash pacotes/json-pointer/tests/run.sh` |
| `cbor` | publicado, 0.1.0 (beta) | Leitura e escrita de CBOR (RFC 8949) sobre Array<stone> de bytes | `pacotes/cbor/` | `bash pacotes/cbor/tests/run.sh` |
| `protobuf` | publicado, 0.1.0 (beta) | Leitura e escrita do formato binario do Protocol Buffers, campo a campo, sem compilador | `pacotes/protobuf/` | `bash pacotes/protobuf/tests/run.sh` |
| `legendas` | publicado, 0.1.0 (beta) | Leitura, escrita, conversao e deslocamento de legendas SRT e WebVTT | `pacotes/legendas/` | `bash pacotes/legendas/tests/run.sh` |
| `grafico` | publicado, 0.1.0 (beta) | Graficos de linhas e barras em SVG, e sparkline e barras em texto para o terminal | `pacotes/grafico/` | `bash pacotes/grafico/tests/run.sh` |
| `union-find` | publicado, 0.1.0 (beta) | Conjuntos disjuntos (union-find) com uniao por tamanho e compressao de caminho | `pacotes/union-find/` | `bash pacotes/union-find/tests/run.sh` |
| `arvore-intervalos` | publicado, 0.1.0 (beta) | Intervalos de inteiros com busca por ponto ou faixa (reservas, agendas, versoes) | `pacotes/arvore-intervalos/` | `bash pacotes/arvore-intervalos/tests/run.sh` |
| `hash-consistente` | publicado, 0.1.0 (beta) | Anel de hash consistente para dividir chaves entre servidores, com pesos e copias | `pacotes/hash-consistente/` | `bash pacotes/hash-consistente/tests/run.sh` |
| `hyperloglog` | publicado, 0.1.0 (beta) | Contagem aproximada de itens distintos com memoria fixa (HyperLogLog) | `pacotes/hyperloglog/` | `bash pacotes/hyperloglog/tests/run.sh` |
| `geo` | publicado, 0.1.0 (beta) | Distancia, rumo e destino entre coordenadas, geohash e ponto em poligono | `pacotes/geo/` | `bash pacotes/geo/tests/run.sh` |
| `agrupamento` | publicado, 0.1.0 (beta) | Agrupamento de pontos por proximidade com k-means, com resultado repetivel | `pacotes/agrupamento/` | `bash pacotes/agrupamento/tests/run.sh` |
| `amostragem` | publicado, 0.1.0 (beta) | Amostra uniforme de um fluxo (reservatorio), sorteio com pesos e sorteio sem repeticao | `pacotes/amostragem/` | `bash pacotes/amostragem/tests/run.sh` |
| `bencode` | publicado, 0.1.0 (beta) | Leitura e escrita de bencode, o formato dos arquivos torrent | `pacotes/bencode/` | `bash pacotes/bencode/tests/run.sh` |
| `bitset` | publicado, 0.1.0 (beta) | Conjunto compacto de inteiros em bits, com uniao, intersecao, diferenca e contagem | `pacotes/bitset/` | `bash pacotes/bitset/tests/run.sh` |
| `bk-tree` | publicado, 0.1.0 (beta) | Indice de palavras para busca aproximada por distancia de edicao (BK-tree) | `pacotes/bk-tree/` | `bash pacotes/bk-tree/tests/run.sh` |
| `cabecalhos-seguranca` | publicado, 0.1.0 (beta) | Cabecalhos HTTP de seguranca: Content-Security-Policy, HSTS e outros | `pacotes/cabecalhos-seguranca/` | `bash pacotes/cabecalhos-seguranca/tests/run.sh` |
| `chave-api` | publicado, 0.1.0 (beta) | Chaves de API com hash, validade, permissoes e revogacao | `pacotes/chave-api/` | `bash pacotes/chave-api/tests/run.sh` |
| `classificador` | publicado, 0.1.0 (beta) | Classificacao de textos por Bayes ingenuo: spam, assunto, sentimento | `pacotes/classificador/` | `bash pacotes/classificador/tests/run.sh` |
| `cnab` | publicado, 0.1.0 (beta) | Remessa CNAB 240 e retorno CNAB 240 e 400 de cobranca bancaria | `pacotes/cnab/` | `bash pacotes/cnab/tests/run.sh` |
| `count-min` | publicado, 0.1.0 (beta) | Contagem aproximada de frequencias com memoria fixa (count-min sketch) | `pacotes/count-min/` | `bash pacotes/count-min/tests/run.sh` |
| `dinheiro-extrato` | publicado, 0.1.0 (beta) | Conciliacao bancaria: casa lancamentos de extrato OFX com boletos, Pix e contas esperadas | `pacotes/dinheiro-extrato/` | `bash pacotes/dinheiro-extrato/tests/run.sh` |
| `dns` | publicado, 0.1.0 (beta) | Consultas DNS: A, AAAA, CNAME, MX, TXT, NS, PTR e SRV | `pacotes/dns/` | `bash pacotes/dns/tests/run.sh` |
| `docx` | publicado, 0.1.0 (beta) | Geracao de documentos .docx com titulos, listas e tabelas | `pacotes/docx/` | `bash pacotes/docx/tests/run.sh` |
| `eml` | publicado, 0.1.0 (beta) | Montagem e leitura de mensagens de e-mail MIME com HTML e anexos | `pacotes/eml/` | `bash pacotes/eml/tests/run.sh` |
| `epub` | publicado, 0.1.0 (beta) | Livros EPUB 3 a partir de Markdown ou XHTML | `pacotes/epub/` | `bash pacotes/epub/tests/run.sh` |
| `etag` | publicado, 0.1.0 (beta) | ETags no servidor e decisao de 304 e 412 por If-None-Match e If-Match | `pacotes/etag/` | `bash pacotes/etag/tests/run.sh` |
| `geojson` | publicado, 0.1.0 (beta) | Leitura e escrita de GeoJSON com pontos, linhas e areas | `pacotes/geojson/` | `bash pacotes/geojson/tests/run.sh` |
| `gpx` | publicado, 0.1.0 (beta) | Trilhas de GPS em GPX: leitura, escrita, distancia, subida e duracao | `pacotes/gpx/` | `bash pacotes/gpx/tests/run.sh` |
| `graphql` | publicado, 0.1.0 (beta) | Leitura e execucao de consultas GraphQL sobre JSON ou funcoes proprias | `pacotes/graphql/` | `bash pacotes/graphql/tests/run.sh` |
| `gtin` | publicado, 0.1.0 (beta) | Validacao de codigos GTIN (EAN e UPC), GTIN-14 de caixa e origem pelo prefixo GS1 | `pacotes/gtin/` | `bash pacotes/gtin/tests/run.sh` |
| `http-range` | publicado, 0.1.0 (beta) | Respostas HTTP parciais: leitura do cabecalho Range, Content-Range e If-Range | `pacotes/http-range/` | `bash pacotes/http-range/tests/run.sh` |
| `idempotencia` | publicado, 0.1.0 (beta) | Chaves de idempotencia: a mesma operacao repetida roda uma vez so | `pacotes/idempotencia/` | `bash pacotes/idempotencia/tests/run.sh` |
| `imap` | publicado, 0.1.0 (beta) | Leitura de caixas de e-mail por IMAP com TLS | `pacotes/imap/` | `bash pacotes/imap/tests/run.sh` |
| `inscricao-estadual` | publicado, 0.1.0 (beta) | Validacao da inscricao estadual (IE) das 27 unidades da federacao | `pacotes/inscricao-estadual/` | `bash pacotes/inscricao-estadual/tests/run.sh` |
| `juros` | publicado, 0.1.0 (beta) | Juros compostos, tabelas Price e SAC, valor presente liquido e taxa interna de retorno | `pacotes/juros/` | `bash pacotes/juros/tests/run.sh` |
| `markov` | publicado, 0.1.0 (beta) | Gera texto no estilo de um corpus com cadeias de Markov de ordem n | `pacotes/markov/` | `bash pacotes/markov/tests/run.sh` |
| `memcached` | publicado, 0.1.0 (beta) | Cliente memcached pelo protocolo de texto | `pacotes/memcached/` | `bash pacotes/memcached/tests/run.sh` |
| `merkle` | publicado, 0.1.0 (beta) | Arvore de Merkle com SHA-256 e provas de inclusao no formato da RFC 6962 | `pacotes/merkle/` | `bash pacotes/merkle/tests/run.sh` |
| `mysql` | publicado, 0.1.0 (beta) | Cliente MySQL e MariaDB pelo protocolo de rede, com parametros e TLS | `pacotes/mysql/` | `bash pacotes/mysql/tests/run.sh` |
| `ntp` | publicado, 0.1.0 (beta) | Hora de um servidor NTP e desvio do relogio local | `pacotes/ntp/` | `bash pacotes/ntp/tests/run.sh` |
| `opml` | publicado, 0.1.0 (beta) | Listas de assinaturas de feeds em OPML | `pacotes/opml/` | `bash pacotes/opml/tests/run.sh` |
| `outbox` | publicado, 0.1.0 (beta) | Publicacao confiavel de eventos gravados na mesma transacao do dado (SQLite) | `pacotes/outbox/` | `bash pacotes/outbox/tests/run.sh` |
| `partidas-dobradas` | publicado, 0.1.0 (beta) | Razao contabil por partidas dobradas, com hierarquia de contas, saldos e balancete | `pacotes/partidas-dobradas/` | `bash pacotes/partidas-dobradas/tests/run.sh` |
| `paseto` | publicado, 0.1.0 (beta) | Tokens PASETO v4.public assinados com Ed25519 | `pacotes/paseto/` | `bash pacotes/paseto/tests/run.sh` |
| `pis-titulo` | publicado, 0.1.0 (beta) | Validacao de PIS/PASEP/NIT e do titulo de eleitor | `pacotes/pis-titulo/` | `bash pacotes/pis-titulo/tests/run.sh` |
| `placa` | publicado, 0.1.0 (beta) | Placas de veiculos brasileiras (antiga e Mercosul), conversao entre elas e RENAVAM | `pacotes/placa/` | `bash pacotes/placa/tests/run.sh` |
| `po` | publicado, 0.1.0 (beta) | Catalogos de traducao gettext (.po) com contexto e plurais | `pacotes/po/` | `bash pacotes/po/tests/run.sh` |
| `quadtree` | publicado, 0.1.0 (beta) | Indice espacial de pontos no plano com busca por retangulo e pelo mais proximo | `pacotes/quadtree/` | `bash pacotes/quadtree/tests/run.sh` |
| `rateio` | publicado, 0.1.0 (beta) | Divide valores em proporcao a pesos sem perder nem criar centavos | `pacotes/rateio/` | `bash pacotes/rateio/tests/run.sh` |
| `regressao` | publicado, 0.1.0 (beta) | Regressao linear simples e multipla por minimos quadrados, com R2 | `pacotes/regressao/` | `bash pacotes/regressao/tests/run.sh` |
| `rope` | publicado, 0.1.0 (beta) | Texto grande com insercao e remocao rapidas no meio, com acesso por linha | `pacotes/rope/` | `bash pacotes/rope/tests/run.sh` |
| `saga` | publicado, 0.1.0 (beta) | Passos com compensacao: se um falha, os anteriores sao desfeitos na ordem inversa | `pacotes/saga/` | `bash pacotes/saga/tests/run.sh` |
| `snowflake` | publicado, 0.1.0 (beta) | Ids de 64 bits ordenaveis por tempo e unicos por maquina (Snowflake) | `pacotes/snowflake/` | `bash pacotes/snowflake/tests/run.sh` |
| `sped` | publicado, 0.1.0 (beta) | Leitura, escrita e conferencia de contagens de arquivos do SPED | `pacotes/sped/` | `bash pacotes/sped/tests/run.sh` |
| `stomp` | publicado, 0.1.0 (beta) | Cliente de mensageria STOMP 1.2 para ActiveMQ, Artemis e RabbitMQ | `pacotes/stomp/` | `bash pacotes/stomp/tests/run.sh` |
| `syslog` | publicado, 0.1.0 (beta) | Envio de mensagens syslog RFC 5424 por UDP | `pacotes/syslog/` | `bash pacotes/syslog/tests/run.sh` |
| `tabelas-fiscais` | publicado, 0.1.0 (beta) | Consulta de tabelas NCM, CFOP, CST e afins carregadas de CSV, com vigencia e hierarquia | `pacotes/tabelas-fiscais/` | `bash pacotes/tabelas-fiscais/tests/run.sh` |
| `torrent` | publicado, 0.1.0 (beta) | Metadados de arquivos .torrent e links magnet | `pacotes/torrent/` | `bash pacotes/torrent/tests/run.sh` |
| `trava-distribuida` | publicado, 0.1.0 (beta) | Trava com prazo entre processos e maquinas, sobre Redis | `pacotes/trava-distribuida/` | `bash pacotes/trava-distribuida/tests/run.sh` |
| `xlsx` | publicado, 0.1.0 (beta) | Geracao de planilhas .xlsx com abas, formulas, datas e valores em reais | `pacotes/xlsx/` | `bash pacotes/xlsx/tests/run.sh` |

Rodar tudo: `bash tests/run_all.sh`. Os testes de `websocket` e `redis` abrem portas fixas em 127.0.0.1;
se alguma estiver ocupada, o teste correspondente falha.

`compressao` está publicado no registro (0.1.0) com licença Apache 2.0. O DEFLATE foi portado do MOON, e o autor do MOON autorizou a licença Apache 2.0 na PR #1 do repositório (fechada, com o texto do autor). Ver `NOTICE`.
Os pacotes de `pacotes/` ainda fora do `registry.json` ficam listados em `catalogo/nao-registrados.json` até a primeira release assinada.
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

## Projetos incorporados

- `pacotes/ofsweb/` é o código oficial do ofsweb, com a documentação e o histórico do antigo repositório `ofsweb`. Não há mais espelho para sincronizar.
- `legado/ofs-logging/` e `legado/ofs-proptest-shrink/` guardam os antigos repositórios, com histórico. Funcionam, mas para uso novo prefira os pacotes `log` e `proptest`. Não são publicados no registro.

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
