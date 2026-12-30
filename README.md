# ofs-libs

Projeto comunitário de bibliotecas para a linguagem [OFS](https://github.com/Samwns/Obsidian-Fault-Script). Reúne pacotes de uso geral (HTTP, parsers, formatos de dados, criptografia, testes e outros) e os distribui pelo gerenciador de pacotes Quarry.

Cada biblioteca fica em `pacotes/<nome>/` com `lib/` (código), `tests/run.sh` (suíte), `ofs.claim` (manifesto do Quarry) e `README.md`. A pasta `docs/adr/` (decisões) pode existir.

- Portal online: `https://adamgabriel1.github.io/ofs-libs/catalogo/`. O GitHub Actions monta o site do GitHub Pages a partir da `main`. O catálogo, detalhes, filtros e status leem `../registry.json` e `status.json` diretamente. A página `catalogo/publicar.html` gera o manifesto e os comandos para propor um pacote por PR. O login e a revisão acontecem no GitHub. Guia: [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Registro do Quarry: `registry.json` (formato 2). Pacotes publicados como releases `quarry-<nome>-<versão>`.
- Licença: Apache 2.0 (`LICENSE`). Origens de código copiado em `NOTICE`.
- Problema de runtime aberto: issue #3 do repositório da linguagem ([Obsidian-Fault-Script](https://github.com/Samwns/Obsidian-Fault-Script/issues/3)).

## Pacotes

Versões, busca e referência de cada pacote ficam no [catálogo](https://adamgabriel1.github.io/ofs-libs/catalogo/).
A suíte de cada um é `bash pacotes/<nome>/tests/run.sh`.

<!-- pacotes:inicio (gerado por tools/gera_status.py) -->

### Web e HTTP

- [`cabecalhos-seguranca`](pacotes/cabecalhos-seguranca/): Cabecalhos HTTP de seguranca: Content-Security-Policy, HSTS e outros
- [`cache-http`](pacotes/cache-http/): Interpreta Cache-Control, Expires, ETag e Last-Modified e calcula validade (RFC 9111)
- [`cookies-assinados`](pacotes/cookies-assinados/): Cookie valor.assinatura com HMAC-SHA256 (hex) e comparacao em tempo constante; chave vem do chamador
- [`cors`](pacotes/cors/): Cabecalhos CORS de resposta e pre-voo OPTIONS, por politica do chamador (funcao pura)
- [`csrf`](pacotes/csrf/): Tokens CSRF sem estado: valor aleatorio + HMAC-SHA256 ligado a uma sessao; chave vem do chamador
- [`etag`](pacotes/etag/): ETags no servidor e decisao de 304 e 412 por If-None-Match e If-Match
- [`feed`](pacotes/feed/): Leitura e escrita de RSS 2.0 e Atom 1.0 em um formato comum
- [`form-urlencoded`](pacotes/form-urlencoded/): application/x-www-form-urlencoded (WHATWG): codifica e decodifica com chaves repetidas, espaco como + e %XX
- [`graphql`](pacotes/graphql/): Leitura e execucao de consultas GraphQL sobre JSON ou funcoes proprias
- [`html-sanitizar`](pacotes/html-sanitizar/): Limpa HTML de terceiros por lista de permissao, com saida remontada e escapada
- [`http-cliente`](pacotes/http-cliente/): Cliente HTTP/1.1 em texto (sem TLS) com GET, POST, cabecalhos, prazo e redirecionamento
- [`http-range`](pacotes/http-range/): Respostas HTTP parciais: leitura do cabecalho Range, Content-Range e If-Range
- [`https-cliente`](pacotes/https-cliente/): Cliente HTTPS/1.1 com OpenSSL do sistema (GET e POST), estende http-cliente
- [`idempotencia`](pacotes/idempotencia/): Chaves de idempotencia: a mesma operacao repetida roda uma vez so
- [`jsonrpc`](pacotes/jsonrpc/): Servidor e cliente JSON-RPC 2.0, com lotes e transporte por entrada e saida padrao (MCP e LSP)
- [`mime-tipos`](pacotes/mime-tipos/): Tipos MIME por extensao, extensoes por tipo, texto/binario e validacao estrutural (RFC 6838)
- [`multipart`](pacotes/multipart/): Parser de multipart/form-data (upload de arquivos) sobre bytes, para o ofsweb
- [`negociacao-http`](pacotes/negociacao-http/): Interpreta Accept, Accept-Language e Accept-Encoding com pesos q (RFC 9110)
- [`ofsweb`](pacotes/ofsweb/): Microframework HTTP para OFS (MVP)
- [`ofsweb-app`](pacotes/ofsweb-app/): Base para aplicacoes web sobre ofsweb: moldura, formularios com CSRF e validacao, login e avisos
- [`openapi`](pacotes/openapi/): Gera a descricao OpenAPI 3.1 a partir das rotas do ofsweb e dos esquemas do pacote schema
- [`opml`](pacotes/opml/): Listas de assinaturas de feeds em OPML
- [`robots`](pacotes/robots/): Leitor de robots.txt (RFC 9309) com grupos por agente, curingas, sitemaps e Crawl-delay
- [`sitemap`](pacotes/sitemap/): Gera sitemap.xml e indice de sitemaps com validacao de URL, data e limites do protocolo
- [`sse`](pacotes/sse/): Leitura e escrita de frames Server-Sent Events (data, event, id, retry, comentarios)
- [`ssg`](pacotes/ssg/): Gerador de site estatico: Markdown com metadados, modelos HTML, etiquetas, feed e sitemap
- [`static`](pacotes/static/): Resolve arquivos estaticos de uma pasta com Content-Type, ETag e Cache-Control, bloqueando path traversal
- [`templates`](pacotes/templates/): Substituição de {{campos}} em texto, com escape HTML por padrão
- [`url`](pacotes/url/): Percent-encoding, decodificacao estrita e divisao de URL e query
- [`webhook`](pacotes/webhook/): Assinatura e verificacao de webhooks no padrao Standard Webhooks, com janela contra repeticao
- [`websocket`](pacotes/websocket/): Servidor e cliente WebSocket (RFC 6455) em OFS, em loopback

### Rede e mensageria

- [`dns`](pacotes/dns/): Consultas DNS: A, AAAA, CNAME, MX, TXT, NS, PTR e SRV
- [`eml`](pacotes/eml/): Montagem e leitura de mensagens de e-mail MIME com HTML e anexos
- [`imap`](pacotes/imap/): Leitura de caixas de e-mail por IMAP com TLS
- [`ip-rede`](pacotes/ip-rede/): Valida e normaliza IPv4/IPv6, parse de CIDR e pertencimento a rede (RFC 791/4291/4632)
- [`mqtt`](pacotes/mqtt/): Cliente MQTT 3.1.1 sobre TCP (QoS 0, sem TLS): CONNECT, PUBLISH, SUBSCRIBE, PINGREQ e DISCONNECT
- [`nats`](pacotes/nats/): Cliente de mensageria NATS: publicar, assinar, grupos de trabalho e pedido com resposta
- [`ntp`](pacotes/ntp/): Hora de um servidor NTP e desvio do relogio local
- [`s3`](pacotes/s3/): Cliente de armazenamento compativel com S3 (AWS, MinIO, R2): envia, baixa, apaga, lista e assina URLs
- [`smtp-cliente`](pacotes/smtp-cliente/): Cliente SMTP (RFC 5321) com STARTTLS (RFC 3207) sobre OpenSSL e AUTH LOGIN/PLAIN (RFC 4954); credenciais so dentro de TLS
- [`stomp`](pacotes/stomp/): Cliente de mensageria STOMP 1.2 para ActiveMQ, Artemis e RabbitMQ
- [`syslog`](pacotes/syslog/): Envio de mensagens syslog RFC 5424 por UDP
- [`torrent`](pacotes/torrent/): Metadados de arquivos .torrent e links magnet

### Bancos de dados e cache

- [`etl`](pacotes/etl/): Pipeline de extracao, transformacao e carga em etapas declaradas: csv, filtra, renomeia, json e sqlite
- [`kv-arquivo`](pacotes/kv-arquivo/): Chave-valor em arquivo de log com CRC-32 e compactacao
- [`lru`](pacotes/lru/): Cache LRU de tamanho limitado
- [`memcached`](pacotes/memcached/): Cliente memcached pelo protocolo de texto
- [`migra`](pacotes/migra/): Migracoes versionadas para sqlite, cada uma em transacao
- [`migra-cli`](pacotes/migra-cli/): Comando que aplica migracoes SQL numeradas de uma pasta num banco SQLite e confere se mudaram
- [`mysql`](pacotes/mysql/): Cliente MySQL e MariaDB pelo protocolo de rede, com parametros e TLS
- [`orm-leve`](pacotes/orm-leve/): Modelos, gravacao, busca, referencias e transacoes sobre SQLite, sem escrever SQL
- [`outbox`](pacotes/outbox/): Publicacao confiavel de eventos gravados na mesma transacao do dado (SQLite)
- [`pool-conexoes`](pacotes/pool-conexoes/): Pool generico de conexoes com limite, espera, teste antes do uso e descarte das ociosas
- [`postgres`](pacotes/postgres/): Cliente PostgreSQL pelo protocolo de rede 3.0: consultas com parametros, transacoes, SCRAM e MD5
- [`redis`](pacotes/redis/): Cliente Redis RESP2 com comandos de alto nivel
- [`sql-construtor`](pacotes/sql-construtor/): Montagem de SELECT, INSERT, UPDATE e DELETE com parametros vinculados, para SQLite e PostgreSQL
- [`sqlcli`](pacotes/sqlcli/): CLI de consultas SELECT em sqlite, com migrações via migra
- [`sqlite`](pacotes/sqlite/): Cliente sqlite para uso local e testes: abrir, executar, consultar com parametros vinculados

### Segurança e criptografia

- [`aead`](pacotes/aead/): Cifra autenticada ChaCha20-Poly1305 e AES-256-GCM sobre o OpenSSL do sistema, com nonce sorteado
- [`blake2`](pacotes/blake2/): Hash BLAKE2b e BLAKE2s (RFC 7693) com tamanho de saida variavel e chave opcional
- [`chacha20`](pacotes/chacha20/): Cifra de fluxo ChaCha20 e autenticador Poly1305 (RFC 8439) isolados, sobre o OpenSSL do sistema
- [`chave-api`](pacotes/chave-api/): Chaves de API com hash, validade, permissoes e revogacao
- [`ed25519`](pacotes/ed25519/): Assinaturas Ed25519 (RFC 8032) sobre OpenSSL do sistema: gerar chaves, assinar e verificar com vetores oficiais
- [`hkdf`](pacotes/hkdf/): Derivacao de chaves HKDF (RFC 5869) com HMAC-SHA-256: extract e expand, saida em hex
- [`hmac`](pacotes/hmac/): HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib, com comparacao em tempo constante
- [`jwks`](pacotes/jwks/): Confere tokens JWT RS256 e ES256 pelas chaves publicas do provedor (JWKS), como o id_token do login OpenID Connect
- [`jwt`](pacotes/jwt/): JWT HS256: assina e verifica com HMAC-SHA256, exp e comparacao em tempo constante
- [`merkle`](pacotes/merkle/): Arvore de Merkle com SHA-256 e provas de inclusao no formato da RFC 6962
- [`oauth2`](pacotes/oauth2/): Login com conta de terceiros por OAuth 2.0 (authorization code com PKCE) e renovacao de token
- [`paseto`](pacotes/paseto/): Tokens PASETO v4.public assinados com Ed25519
- [`random`](pacotes/random/): Bytes aleatorios seguros e tokens hex/urlsafe sobre random.secure_bytes da stdlib
- [`scrypt`](pacotes/scrypt/): Guarda e confere senhas com scrypt (RFC 7914), pelo OpenSSL do sistema
- [`senha`](pacotes/senha/): PBKDF2-HMAC-SHA256 (RFC 8018) para derivar e verificar senhas, com comparacao em tempo constante
- [`sha512`](pacotes/sha512/): SHA-512 (FIPS 180-4) sobre bytes e strings, saida em hex minusculo
- [`totp`](pacotes/totp/): TOTP (RFC 6238) com HMAC-SHA256 e base32 (RFC 4648), janela de verificacao +-1
- [`x25519`](pacotes/x25519/): Troca de chaves Diffie-Hellman X25519 (RFC 7748) sobre o OpenSSL do sistema

### Formatos de dados

- [`bencode`](pacotes/bencode/): Leitura e escrita de bencode, o formato dos arquivos torrent
- [`cbor`](pacotes/cbor/): Leitura e escrita de CBOR (RFC 8949) sobre Array<stone> de bytes
- [`csv`](pacotes/csv/): Leitura e escrita de CSV (RFC 4180)
- [`env`](pacotes/env/): Carrega .env com precedencia sistema > arquivo e interpolacao ${NOME}
- [`frontmatter`](pacotes/frontmatter/): Separa o bloco inicial "---" (metadados YAML) do corpo Markdown, devolvendo metadados e corpo
- [`geojson`](pacotes/geojson/): Leitura e escrita de GeoJSON com pontos, linhas e areas
- [`gpx`](pacotes/gpx/): Trilhas de GPS em GPX: leitura, escrita, distancia, subida e duracao
- [`ical`](pacotes/ical/): Leitura e escrita de iCalendar (RFC 5545) com eventos, alarmes e expansao de recorrencias RRULE
- [`ini`](pacotes/ini/): Leitura de arquivos INI e .env (secoes, chave = valor, comentarios, aspas)
- [`json`](pacotes/json/): JSON com linha e coluna nos erros de parse e leitura de campo com validacao de tipo, sobre a stdlib json.ofs
- [`json-pointer`](pacotes/json-pointer/): JSON Pointer (RFC 6901) e JSON Patch (RFC 6902) sobre os nos da stdlib json
- [`json-resposta`](pacotes/json-resposta/): Extrai o primeiro objeto/array JSON valido de um texto livre (cerca ```json, prosa), com erro e posicao quando nao ha JSON valido
- [`jsonl`](pacotes/jsonl/): JSON Lines: leitura e escrita com o numero da linha no erro de parse
- [`msgpack`](pacotes/msgpack/): Serializacao binaria MessagePack (pack e unpack) sobre Array<stone> de bytes
- [`po`](pacotes/po/): Catalogos de traducao gettext (.po) com contexto e plurais
- [`protobuf`](pacotes/protobuf/): Leitura e escrita do formato binario do Protocol Buffers, campo a campo, sem compilador
- [`schema`](pacotes/schema/): Validacao declarativa de estruturas achatadas (tipos, obrigatorios, opcionais, listas) com erro por caminho
- [`toml`](pacotes/toml/): Subconjunto de TOML para ofs.claim e configs simples
- [`vcard`](pacotes/vcard/): Leitura e escrita de contatos vCard 3.0 e 4.0
- [`xml`](pacotes/xml/): Parser XML minimo e escrita com escape
- [`yaml`](pacotes/yaml/): Subconjunto de YAML (mapas, listas e escalares) para stone

### Codificação e compressão

- [`ascii85`](pacotes/ascii85/): Codificacao Ascii85 da Adobe (PDF e PostScript) e Z85 (ZeroMQ)
- [`base32`](pacotes/base32/): Base32 (RFC 4648) com e sem padding e a variante Extended Hex, com decodificacao canonica estrita
- [`base58`](pacotes/base58/): Codificacao Base58 (alfabeto do Bitcoin) e Base58Check com soma SHA-256 dupla
- [`binario`](pacotes/binario/): Leitura e escrita de inteiros e bytes em buffers crus, com endianness, offset e verificacao de limites
- [`codificacao`](pacotes/codificacao/): Base64 (RFC 4648) e SHA-1 (FIPS 180-4) sobre bytes
- [`compressao`](pacotes/compressao/): Compressao e descompressao: zlib, gzip e deflate cru (RFC 1950/1951/1952)
- [`crc`](pacotes/crc/): CRC-8, CRC-16 e CRC-32 em doze configuracoes do catalogo, em partes e com parametros proprios
- [`hex`](pacotes/hex/): Codificacao e decodificacao hexadecimal (base16) de bytes para stone
- [`link-codigo`](pacotes/link-codigo/): Codifica programa-fonte em fragmento de URL (zlib + base64url) e decodifica de volta
- [`tar`](pacotes/tar/): Leitura e escrita de arquivos tar (formato ustar) sobre memoria crua, sem gzip
- [`zip`](pacotes/zip/): Leitura de arquivo zip sobre bytes: lista entradas e extrai com CRC-32 (stored e deflate)

### Documentos e imagens

- [`codigo-barras`](pacotes/codigo-barras/): Gera EAN-13, EAN-8, Code 128 e ITF (boleto) em SVG ou PNG
- [`docsite`](pacotes/docsite/): Gera um site estático com índice e página por pacote a partir dos README
- [`docx`](pacotes/docx/): Geracao de documentos .docx com titulos, listas e tabelas
- [`epub`](pacotes/epub/): Livros EPUB 3 a partir de Markdown ou XHTML
- [`grafico`](pacotes/grafico/): Graficos de linhas e barras em SVG, e sparkline e barras em texto para o terminal
- [`imagem-png`](pacotes/imagem-png/): Leitura e escrita de PNG: todos os tipos de cor, 1 a 16 bits, transparencia e Adam7
- [`legendas`](pacotes/legendas/): Leitura, escrita, conversao e deslocamento de legendas SRT e WebVTT
- [`markdown`](pacotes/markdown/): Subconjunto de Markdown para HTML (titulos, listas, codigo, enfase, links seguros)
- [`oes-odl`](pacotes/oes-odl/): Compila arquivos .oes para CSS e .odl para HTML5 pelas ferramentas oesc e odlc do ofs
- [`pdf`](pacotes/pdf/): Geracao de PDF 1.4 (subconjunto): paginas, texto, linhas, retangulos, fontes padrao e xref com offsets corretos
- [`qrcode`](pacotes/qrcode/): Geracao de QR Code (ISO/IEC 18004) em modo byte, niveis L/M/Q/H, versoes 1 a 10, com matriz, ASCII e SVG
- [`xlsx`](pacotes/xlsx/): Geracao de planilhas .xlsx com abas, formulas, datas e valores em reais

### Texto e idiomas

- [`diff`](pacotes/diff/): Diferenca entre textos e linhas pelo algoritmo de Myers, com operacoes igual/inserir/remover e formato unificado simples
- [`diff-binario`](pacotes/diff-binario/): Remendo binario compacto entre duas sequencias de bytes, com CRC-32 das duas pontas
- [`i18n`](pacotes/i18n/): Catalogo de mensagens por idioma, plural simples e formato de numero
- [`levenshtein`](pacotes/levenshtein/): Distancia de edicao (Levenshtein) por caractere Unicode, com limite maximo e busca de candidatos proximos
- [`normalizacao-unicode`](pacotes/normalizacao-unicode/): Normalizacao Unicode NFC, NFD, NFKC e NFKD (UAX #15) com tabelas embutidas (Unicode 15.0.0)
- [`numero-extenso`](pacotes/numero-extenso/): Numeros por extenso em portugues: cardinais, ordinais e valores em reais
- [`numeros-romanos`](pacotes/numeros-romanos/): Conversao entre inteiros de 1 a 3999 e algarismos romanos canonicos
- [`patch`](pacotes/patch/): Aplica um diff unificado a um texto (inverso de diff), sem fuzzy matching; recusa texto com byte nulo quando a entrada chega com comprimento (limite em README)
- [`pcombinator`](pacotes/pcombinator/): Biblioteca de parser combinators em OFS
- [`plural-pt`](pacotes/plural-pt/): Plural e singular em portugues por regras e excecoes, e contagem com a forma certa
- [`radical-pt`](pacotes/radical-pt/): Radical de palavras em portugues pelo algoritmo Snowball, para busca e agrupamento
- [`regex`](pacotes/regex/): Motor de expressoes regulares sem retrocesso (Thompson + Pike)
- [`rope`](pacotes/rope/): Texto grande com insercao e remocao rapidas no meio, com acesso por linha
- [`slug`](pacotes/slug/): Texto para slug de URL: minusculas, sem acentos, separadores em um unico traco
- [`texto-unicode`](pacotes/texto-unicode/): Validacao UTF-8, contagem de code points e grafemas simples, decodificacao e codificacao de code points
- [`tokenizador`](pacotes/tokenizador/): Divide texto em portugues em palavras, numeros, URLs, e-mails e pontuacao, com posicao; frases, n-gramas e normalizacao

### Busca e IA

- [`agrupamento`](pacotes/agrupamento/): Agrupamento de pontos por proximidade com k-means, com resultado repetivel
- [`busca-texto`](pacotes/busca-texto/): Indice de busca em memoria com relevancia BM25 para textos em portugues, com radical e sem acento
- [`classificador`](pacotes/classificador/): Classificacao de textos por Bayes ingenuo: spam, assunto, sentimento
- [`llm-cliente`](pacotes/llm-cliente/): Conversa com modelos de linguagem pela API chat completions, em provedores e servidores locais
- [`markov`](pacotes/markov/): Gera texto no estilo de um corpus com cadeias de Markov de ordem n
- [`mcp`](pacotes/mcp/): Servidor MCP (Model Context Protocol): oferece funcoes do programa como ferramentas para assistentes de IA
- [`tokens`](pacotes/tokens/): Estimativa aproximada de tokens (ceil(code_points / 4)) e truncamento em fronteira de code point. Nao e o tokenizador de nenhum modelo
- [`vetores`](pacotes/vetores/): Produto escalar, norma, similaridade cosseno e top-k sobre listas de f64 para stone

### Terminal e automação

- [`automacao-cli`](pacotes/automacao-cli/): Executor de tarefas em TOML com dependencias, tempo limite e execucao so do que mudou
- [`cli`](pacotes/cli/): Leitura de argumentos de linha de comando
- [`cor-terminal`](pacotes/cor-terminal/): Sequencias ANSI de estilo e cor para terminal (negrito, sublinhado, 256 cores, reset) com modo ligado/desligado definido pelo chamador
- [`entrada-terminal`](pacotes/entrada-terminal/): Perguntas, confirmacoes, selecao de opcoes e leitura de senha (que recusa sem controle de eco) no terminal
- [`processo`](pacotes/processo/): Executa comando externo com argumentos em lista, captura stdout, stderr, codigo, duracao e tempo limite
- [`progresso`](pacotes/progresso/): Barra de progresso, percentual e spinner para saida de terminal; animacao so com tty informado pelo chamador
- [`tabela`](pacotes/tabela/): Impressao de tabelas alinhadas em texto (grade ASCII, alinhamento por coluna) para stone

### Arquivos e pastas

- [`arquivo-atomico`](pacotes/arquivo-atomico/): Gravacao atomica de arquivo: temporario no mesmo diretorio e renomeacao, com validacao do destino
- [`caminho`](pacotes/caminho/): Manipulacao de caminhos com "/" para stone: juntar, normalizar, diretorio, nome e extensao
- [`fs-walk`](pacotes/fs-walk/): Percorre diretorios recursivamente com filtros de inclusao e exclusao (glob), listando arquivos, pastas e tamanho
- [`glob`](pacotes/glob/): Casamento de caminho com padrao glob (*, **, ?) e listagem de arquivos por padrao
- [`observa-arquivos`](pacotes/observa-arquivos/): Data de modificacao, tamanho e tipo de arquivos, e aviso de criados, mudados e apagados numa pasta
- [`temporario`](pacotes/temporario/): Arquivos e diretorios temporarios com nomes unicos (entropia) e remocao restrita ao proprio escopo

### Testes e medição

- [`bench`](pacotes/bench/): Mede a duracao de uma execucao de funcao em ms (chrono.mono_ms)
- [`fixtures`](pacotes/fixtures/): Carrega dados de teste (texto e bytes) de uma pasta padrao, com conferencia de existencia
- [`fuzz`](pacotes/fuzz/): Busca de entradas que quebram uma funcao, por mutacao de exemplos, com encolhimento da falha
- [`mock`](pacotes/mock/): Dubles de teste: respostas combinadas, sequencias, erros e conferencia das chamadas
- [`ofstest`](pacotes/ofstest/): Harness de testes em OFS com PASS/FAIL e resumo
- [`proptest`](pacotes/proptest/): Testes baseados em propriedades com geradores e encolhimento (shrink) de inteiro e texto
- [`snapshot`](pacotes/snapshot/): Testes de snapshot com arquivo de referencia: comparacao com diff na falha e atualizacao apenas explicita
- [`testes-bdd`](pacotes/testes-bdd/): Cenarios de teste em portugues (Dado, Quando, Entao) ligados a funcoes por frases-modelo

### Estruturas de dados e algoritmos

- [`amostragem`](pacotes/amostragem/): Amostra uniforme de um fluxo (reservatorio), sorteio com pesos e sorteio sem repeticao
- [`arvore-intervalos`](pacotes/arvore-intervalos/): Intervalos de inteiros com busca por ponto ou faixa (reservas, agendas, versoes)
- [`arvore-ordenada`](pacotes/arvore-ordenada/): Mapa ordenado por chave (texto) em memoria, sobre arvore AVL, com busca por intervalo
- [`bitset`](pacotes/bitset/): Conjunto compacto de inteiros em bits, com uniao, intersecao, diferenca e contagem
- [`bk-tree`](pacotes/bk-tree/): Indice de palavras para busca aproximada por distancia de edicao (BK-tree)
- [`bloom`](pacotes/bloom/): Filtro de Bloom para textos, dimensionado por quantidade e taxa de falso positivo
- [`busca-binaria`](pacotes/busca-binaria/): Busca binaria generica: limite inferior e superior, faixa de iguais, insercao ordenada e busca por predicado
- [`caminho-minimo`](pacotes/caminho-minimo/): Dijkstra com fila de prioridade e A* sobre o Grafo do pacote grafo
- [`colecoes`](pacotes/colecoes/): Fila FIFO, pilha LIFO e conjunto para stone e obsidian
- [`count-min`](pacotes/count-min/): Contagem aproximada de frequencias com memoria fixa (count-min sketch)
- [`genericos`](pacotes/genericos/): Tipos genericos de uso geral: opcao, resultado, par, fila de duas pontas, fila de prioridade e conjunto
- [`grafo`](pacotes/grafo/): Grafo dirigido com pesos: BFS, DFS, Dijkstra e ordenacao topologica
- [`hash-consistente`](pacotes/hash-consistente/): Anel de hash consistente para dividir chaves entre servidores, com pesos e copias
- [`heap`](pacotes/heap/): Fila de prioridade binaria minima (min-heap) para stone
- [`hyperloglog`](pacotes/hyperloglog/): Contagem aproximada de itens distintos com memoria fixa (HyperLogLog)
- [`imutavel`](pacotes/imutavel/): Lista e mapa imutaveis genericos, com versoes que compartilham memoria (arvore AVL persistente)
- [`ordenacao`](pacotes/ordenacao/): Ordenacao generica no lugar com comparador: insercao, mesclagem, rapida e heap
- [`quadtree`](pacotes/quadtree/): Indice espacial de pontos no plano com busca por retangulo e pelo mais proximo
- [`sequencia-hash`](pacotes/sequencia-hash/): Hash rolante (Rabin-Karp) para buscar varios padroes, achar trechos repetidos e o maior trecho comum
- [`trie`](pacotes/trie/): Arvore de prefixos para busca exata e autocomplete por prefixo
- [`union-find`](pacotes/union-find/): Conjuntos disjuntos (union-find) com uniao por tamanho e compressao de caminho

### Matemática e unidades

- [`bigint`](pacotes/bigint/): Inteiros de precisao arbitraria com sinal: soma, multiplicacao, divisao, potencia, potencia modular e mdc
- [`complexos`](pacotes/complexos/): Numeros complexos: aritmetica, modulo, argumento, exponencial, raiz, potencia e equacao do segundo grau
- [`decimal`](pacotes/decimal/): Decimal de escala fixa (inteiro com escala) para valores monetarios, sem float
- [`estatistica`](pacotes/estatistica/): Media, variancia, desvio padrao, minimo, maximo, mediana e percentis para stone
- [`fracoes`](pacotes/fracoes/): Numeros racionais exatos sobre inteiros de 64 bits, sempre reduzidos, com deteccao de estouro
- [`geo`](pacotes/geo/): Distancia, rumo e destino entre coordenadas, geohash e ponto em poligono
- [`juros`](pacotes/juros/): Juros compostos, tabelas Price e SAC, valor presente liquido e taxa interna de retorno
- [`matriz`](pacotes/matriz/): Algebra linear densa: produto, transposta, determinante, inversa e sistemas lineares
- [`rateio`](pacotes/rateio/): Divide valores em proporcao a pesos sem perder nem criar centavos
- [`regressao`](pacotes/regressao/): Regressao linear simples e multipla por minimos quadrados, com R2
- [`unidades`](pacotes/unidades/): Conversao entre unidades de comprimento, massa, tempo, area, volume, velocidade, dados, energia, potencia, pressao, angulo e temperatura

### Datas e identificadores

- [`cron`](pacotes/cron/): Expressoes cron de 5 campos e proximo disparo em UTC (sem fusos)
- [`data-hora-fuso`](pacotes/data-hora-fuso/): Conversao entre UTC e hora local por fuso IANA, com horario de verao e historico (TZif, RFC 8536)
- [`datas`](pacotes/datas/): Parser e formatacao de datas ISO 8601 (AAAA-MM-DD, com hora HH:MM:SS e Z), com ano bissexto
- [`id-curto`](pacotes/id-curto/): Identificadores curtos para URL, aleatorios sem vies ou a partir de inteiros em Base62
- [`semver`](pacotes/semver/): Versoes e faixas semver (MAJOR.MINOR.PATCH, ^, ~, comparadores)
- [`snowflake`](pacotes/snowflake/): Ids de 64 bits ordenaveis por tempo e unicos por maquina (Snowflake)
- [`tempo-relativo`](pacotes/tempo-relativo/): Instantes e duracoes em portugues: ha 3 minutos, em 2 dias, ontem, 1 h 30 min
- [`ulid`](pacotes/ulid/): Identificadores ULID ordenaveis por data, com gerador monotonico
- [`uuid`](pacotes/uuid/): UUID v4 e v7 com validacao, sobre random.secure_bytes da stdlib

### Brasil e finanças

- [`boleto`](pacotes/boleto/): Linha digitavel e codigo de barras de boletos bancarios e de arrecadacao, com vencimento e valor
- [`cnab`](pacotes/cnab/): Remessa CNAB 240 e retorno CNAB 240 e 400 de cobranca bancaria
- [`dinheiro-extrato`](pacotes/dinheiro-extrato/): Conciliacao bancaria: casa lancamentos de extrato OFX com boletos, Pix e contas esperadas
- [`docs-br`](pacotes/docs-br/): Validacao, digitos verificadores e mascaras de CPF, CNPJ (numerico e alfanumerico) e CEP
- [`feriados-br`](pacotes/feriados-br/): Feriados nacionais do Brasil, Pascoa e datas moveis, e calculo de dias uteis
- [`gtin`](pacotes/gtin/): Validacao de codigos GTIN (EAN e UPC), GTIN-14 de caixa e origem pelo prefixo GS1
- [`iban`](pacotes/iban/): Validacao, montagem e formatacao de IBAN com tamanho por pais e mod 97
- [`inscricao-estadual`](pacotes/inscricao-estadual/): Validacao da inscricao estadual (IE) das 27 unidades da federacao
- [`luhn`](pacotes/luhn/): Algoritmo de Luhn: validacao, digito verificador, IMEI e ocultacao de numero de cartao
- [`moeda`](pacotes/moeda/): Valores em reais sobre decimal: formatar, ler, arredondar, calcular percentual e ratear sem perder centavos
- [`nfe`](pacotes/nfe/): Chave de acesso de NF-e, NFC-e e CT-e e leitura dos dados principais do XML da NF-e
- [`ofx`](pacotes/ofx/): Leitor de extratos bancarios OFX (1.x SGML e 2.x XML) com contas, saldos e lancamentos em centavos
- [`partidas-dobradas`](pacotes/partidas-dobradas/): Razao contabil por partidas dobradas, com hierarquia de contas, saldos e balancete
- [`pis-titulo`](pacotes/pis-titulo/): Validacao de PIS/PASEP/NIT e do titulo de eleitor
- [`pix`](pacotes/pix/): Codigo copia e cola do Pix (BR Code): gera, le, confere e desenha o QR Code
- [`placa`](pacotes/placa/): Placas de veiculos brasileiras (antiga e Mercosul), conversao entre elas e RENAVAM
- [`sped`](pacotes/sped/): Leitura, escrita e conferencia de contagens de arquivos do SPED
- [`tabelas-fiscais`](pacotes/tabelas-fiscais/): Consulta de tabelas NCM, CFOP, CST e afins carregadas de CSV, com vigencia e hierarquia
- [`validador-br`](pacotes/validador-br/): Valida e formata CPF, CNPJ, CEP e chave Pix com o motivo do erro, e gera CPF e CNPJ para testes

### Arquitetura e resiliência

- [`atores`](pacotes/atores/): Atores com estado proprio, caixa de mensagens, resposta e reinicio apos falha
- [`circuit-breaker`](pacotes/circuit-breaker/): Disjuntor para chamadas a servicos que falham, com estados fechado, aberto e meio-aberto
- [`dados-orientado`](pacotes/dados-orientado/): ECS: entidades, componentes em colunas e consultas, com numeros de entidade que nao se confundem
- [`declarativo-regras`](pacotes/declarativo-regras/): Regras de negocio em texto (se ... entao ...), com prioridade, encadeamento e explicacao
- [`eventos`](pacotes/eventos/): Assinatura e emissao de eventos por topico, sincrono
- [`fila-trabalhos`](pacotes/fila-trabalhos/): Fila de trabalhos em memoria com trabalhadores, tentativas (retry) e agendamento (cron)
- [`flags`](pacotes/flags/): Feature flags por nome, com porcentagem estavel de chaves, listas de excecao e leitura de arquivo texto
- [`funcional`](pacotes/funcional/): Funcoes de ordem superior genericas: mapa, filtra, reduz, agrupa, compoe, parcial e memo
- [`log`](pacotes/log/): Logger com niveis, texto ou JSON, campos e redacao de sensiveis
- [`logica`](pacotes/logica/): Programacao em logica: fatos, regras, consultas, listas, contas, negacao e corte
- [`lumina`](pacotes/lumina/): Lexer, parser, maquina virtual e ferramentas do Lumina escritos em OFS
- [`maquina-estados`](pacotes/maquina-estados/): Maquina de estados com tabela de transicoes; recusa transicao invalida sem mudar de estado
- [`metricas`](pacotes/metricas/): Contadores, medidores e histogramas com rotulos no formato texto do Prometheus
- [`oop`](pacotes/oop/): Padroes de POO para OFS: classes, heranca por composicao, habit, decorators com geode e geradores como maquina de estados
- [`rastreio`](pacotes/rastreio/): Cabecalhos traceparent e tracestate (W3C Trace Context) para rastreamento distribuido
- [`ratelimit`](pacotes/ratelimit/): Token bucket por chave, com estado limitado (usa lru)
- [`reativo`](pacotes/reativo/): Valores derivados que se recalculam sozinhos quando as fontes mudam, com lotes e observadores
- [`retry`](pacotes/retry/): Retry com backoff exponencial, jitter e prazo absoluto
- [`saga`](pacotes/saga/): Passos com compensacao: se um falha, os anteriores sao desfeitos na ordem inversa
- [`trava-distribuida`](pacotes/trava-distribuida/): Trava com prazo entre processos e maquinas, sobre Redis

<!-- pacotes:fim -->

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
publica `catalogo/documentacao.json` junto com o site. A origem do GitHub
Pages é **GitHub Actions** (**Settings → Pages → Source**).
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
5. Ponha o pacote em uma categoria de `catalogo/categorias.json` e rode `python3 tools/gera_status.py`, que atualiza `catalogo/status.json` e a lista deste README.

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
