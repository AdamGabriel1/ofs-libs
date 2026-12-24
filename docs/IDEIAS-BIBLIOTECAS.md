# Ideias de novas bibliotecas

Lista de bibliotecas que ainda não existem no repositório. Não é compromisso: cada ideia precisa de
pedido, escopo e testes antes de virar pacote (ver `docs/PROCESSO-DE-RELEASE.md`).

Data: 2026-12-10. Revisada em 2026-12-23: 169 pacotes publicados e 20 novos aguardando publicação.

## Já existem (não repetir)

Todos os pacotes de `pacotes/`. A lista atual fica no `README.md` e em `catalogo/status.json`.

## Recomendadas

Vêm da análise de 2026-12-10 (agente `research`), já cruzada com os pacotes acima. Ordem: da mais
para a menos valiosa.

1. **senha** (implementada: `pacotes/senha`, 0.1.0): hash de senha com PBKDF2-HMAC-SHA256 sobre `hmac` e `sha256` da stdlib. Complexidade média. Precisa de revisão de segurança antes de uso real.
2. **cookies-assinados** (implementada: `pacotes/cookies-assinados`, 0.1.0): gerar e validar `Cookie`/`Set-Cookie` com HMAC, sem estado no servidor. Complexidade pequena. Fica fora da sessão do `ofsweb` (que já tem `ofs_sid` em memória), para não duplicar.
3. **colecoes** (implementada: `pacotes/colecoes`, 0.1.0): fila FIFO, pilha e conjunto. Complexidade pequena. `heap` e `lru` não cobrem isso; é base para 4 e 6.
4. **fila-trabalhos** (implementada: `pacotes/fila-trabalhos`, 0.1.0, publicada): fila com trabalhadores, tentativas e agendamento, em memória. Complexidade média. Reaproveita `retry` e `cron`; Redis fica para depois.
5. **maquina-estados** (implementada: `pacotes/maquina-estados`, 0.1.0, publicada): tabela de transições que recusa transições inválidas. Complexidade pequena a média. Útil para pedidos, conexões e protocolos.
6. **eventos** (implementada: `pacotes/eventos`, 0.1.0 beta): emissor e assinante com cancelamento de inscrição. Complexidade pequena. Desacopla `log`, `websocket` e a aplicação.
7. **decimal** (implementada: `pacotes/decimal`, 0.1.0, publicada): aritmética inteira com escala, para valores monetários sem `float`. Complexidade média. Falta confirmar a largura do tipo inteiro na especificação da linguagem antes de implementar.
8. **bench** (implementada: `pacotes/bench`, 0.1.0): medição de tempo de funções com `mono_ms`. Complexidade pequena. Dá base para decisões de performance.
9. **mqtt** (implementada: `pacotes/mqtt`, 0.1.0, publicada): cliente MQTT 3.1.1 sobre TCP. Complexidade grande. Para IoT, junto com `websocket`.
10. **etl** (implementada: `pacotes/etl`, 0.1.0, publicada): pipeline de extração, transformação e carga em etapas declaradas, compondo `csv`, `json` e `sqlcli`. Complexidade grande. É composição, não duplica nenhum pacote.

## Implementadas em 2026-12-23

Todas em 0.1.0, ainda não publicadas:

- **pix**: Codigo copia e cola do Pix (BR Code): gera, le, confere e desenha o QR Code.
- **boleto**: Linha digitavel e codigo de barras de boletos bancarios e de arrecadacao, com vencimento e valor.
- **nfe**: Chave de acesso de NF-e, NFC-e e CT-e e leitura dos dados principais do XML da NF-e.
- **codigo-barras**: Gera EAN-13, EAN-8, Code 128 e ITF (boleto) em SVG ou PNG.
- **jsonrpc**: Servidor e cliente JSON-RPC 2.0, com lotes e transporte por entrada e saida padrao (MCP e LSP).
- **openapi**: Gera a descricao OpenAPI 3.1 a partir das rotas do ofsweb e dos esquemas do pacote schema.
- **oauth2**: Login com conta de terceiros por OAuth 2.0 (authorization code com PKCE) e renovacao de token.
- **webhook**: Assinatura e verificacao de webhooks no padrao Standard Webhooks, com janela contra repeticao.
- **s3**: Cliente de armazenamento compativel com S3 (AWS, MinIO, R2): envia, baixa, apaga, lista e assina URLs.
- **postgres**: Cliente PostgreSQL pelo protocolo de rede 3.0: consultas com parametros, transacoes, SCRAM e MD5.
- **json-pointer**: JSON Pointer (RFC 6901) e JSON Patch (RFC 6902) sobre os nos da stdlib json.
- **cbor**: Leitura e escrita de CBOR (RFC 8949) sobre Array<stone> de bytes.
- **protobuf**: Leitura e escrita do formato binario do Protocol Buffers, campo a campo, sem compilador.
- **legendas**: Leitura, escrita, conversao e deslocamento de legendas SRT e WebVTT.
- **grafico**: Graficos de linhas e barras em SVG, e sparkline e barras em texto para o terminal.
- **union-find**: Conjuntos disjuntos (union-find) com uniao por tamanho e compressao de caminho.
- **arvore-intervalos**: Intervalos de inteiros com busca por ponto ou faixa (reservas, agendas, versoes).
- **hash-consistente**: Anel de hash consistente para dividir chaves entre servidores, com pesos e copias.
- **hyperloglog**: Contagem aproximada de itens distintos com memoria fixa (HyperLogLog).
- **geo**: Distancia, rumo e destino entre coordenadas, geohash e ponto em poligono.

## Implementadas em 2026-12-24

Todas em 0.1.0, ainda não publicadas:

- **agrupamento**: Agrupamento de pontos por proximidade com k-means, com resultado repetivel.
- **amostragem**: Amostra uniforme de um fluxo (reservatorio), sorteio com pesos e sorteio sem repeticao.
- **bencode**: Leitura e escrita de bencode, o formato dos arquivos torrent.
- **bitset**: Conjunto compacto de inteiros em bits, com uniao, intersecao, diferenca e contagem.
- **bk-tree**: Indice de palavras para busca aproximada por distancia de edicao (BK-tree).
- **cabecalhos-seguranca**: Cabecalhos HTTP de seguranca: Content-Security-Policy, HSTS e outros.
- **chave-api**: Chaves de API com hash, validade, permissoes e revogacao.
- **classificador**: Classificacao de textos por Bayes ingenuo: spam, assunto, sentimento.
- **cnab**: Remessa CNAB 240 e retorno CNAB 240 e 400 de cobranca bancaria.
- **count-min**: Contagem aproximada de frequencias com memoria fixa (count-min sketch).
- **dinheiro-extrato**: Conciliacao bancaria: casa lancamentos de extrato OFX com boletos, Pix e contas esperadas.
- **dns**: Consultas DNS: A, AAAA, CNAME, MX, TXT, NS, PTR e SRV.
- **docx**: Geracao de documentos .docx com titulos, listas e tabelas.
- **eml**: Montagem e leitura de mensagens de e-mail MIME com HTML e anexos.
- **epub**: Livros EPUB 3 a partir de Markdown ou XHTML.
- **etag**: ETags no servidor e decisao de 304 e 412 por If-None-Match e If-Match.
- **geojson**: Leitura e escrita de GeoJSON com pontos, linhas e areas.
- **gpx**: Trilhas de GPS em GPX: leitura, escrita, distancia, subida e duracao.
- **graphql**: Leitura e execucao de consultas GraphQL sobre JSON ou funcoes proprias.
- **gtin**: Validacao de codigos GTIN (EAN e UPC), GTIN-14 de caixa e origem pelo prefixo GS1.
- **http-range**: Respostas HTTP parciais: leitura do cabecalho Range, Content-Range e If-Range.
- **idempotencia**: Chaves de idempotencia: a mesma operacao repetida roda uma vez so.
- **imap**: Leitura de caixas de e-mail por IMAP com TLS.
- **inscricao-estadual**: Validacao da inscricao estadual (IE) das 27 unidades da federacao.
- **juros**: Juros compostos, tabelas Price e SAC, valor presente liquido e taxa interna de retorno.
- **markov**: Gera texto no estilo de um corpus com cadeias de Markov de ordem n.
- **memcached**: Cliente memcached pelo protocolo de texto.
- **merkle**: Arvore de Merkle com SHA-256 e provas de inclusao no formato da RFC 6962.
- **mysql**: Cliente MySQL e MariaDB pelo protocolo de rede, com parametros e TLS.
- **ntp**: Hora de um servidor NTP e desvio do relogio local.
- **opml**: Listas de assinaturas de feeds em OPML.
- **outbox**: Publicacao confiavel de eventos gravados na mesma transacao do dado (SQLite).
- **partidas-dobradas**: Razao contabil por partidas dobradas, com hierarquia de contas, saldos e balancete.
- **paseto**: Tokens PASETO v4.public assinados com Ed25519.
- **pis-titulo**: Validacao de PIS/PASEP/NIT e do titulo de eleitor.
- **placa**: Placas de veiculos brasileiras (antiga e Mercosul), conversao entre elas e RENAVAM.
- **po**: Catalogos de traducao gettext (.po) com contexto e plurais.
- **quadtree**: Indice espacial de pontos no plano com busca por retangulo e pelo mais proximo.
- **rateio**: Divide valores em proporcao a pesos sem perder nem criar centavos.
- **regressao**: Regressao linear simples e multipla por minimos quadrados, com R2.
- **rope**: Texto grande com insercao e remocao rapidas no meio, com acesso por linha.
- **saga**: Passos com compensacao: se um falha, os anteriores sao desfeitos na ordem inversa.
- **snowflake**: Ids de 64 bits ordenaveis por tempo e unicos por maquina (Snowflake).
- **sped**: Leitura, escrita e conferencia de contagens de arquivos do SPED.
- **stomp**: Cliente de mensageria STOMP 1.2 para ActiveMQ, Artemis e RabbitMQ.
- **syslog**: Envio de mensagens syslog RFC 5424 por UDP.
- **tabelas-fiscais**: Consulta de tabelas NCM, CFOP, CST e afins carregadas de CSV, com vigencia e hierarquia.
- **torrent**: Metadados de arquivos .torrent e links magnet.
- **trava-distribuida**: Trava com prazo entre processos e maquinas, sobre Redis.
- **xlsx**: Geracao de planilhas .xlsx com abas, formulas, datas e valores em reais.

## Descartadas por enquanto

- **observa-arquivos**: a linguagem não tem `stat`/mtime (ver `static` e `datas`).
- **data-hora-fuso**: depende de ler tzdata, e `fs.read` corta em NUL.
- **cookies-sessao** (como estava): duplicava o `ofsweb`. Substituída por **cookies-assinados**.
- **ssg**: seria evolução direta de `docsite`, não biblioteca nova.
- **testes-bdd** e **automacao-cli**: viáveis, mas se sobrepõem a `ofstest`, `cli` e `toml` e têm menor valor.
- **funcional** e **imutavel**: exigem genéricos ou closures que os exemplos atuais não mostram.

## Sem avaliação ainda

Não foram analisadas na revisão de 2026-12-10. Ficam como registro, sem prioridade:

- **aead** (AES-GCM ou ChaCha20-Poly1305): alto risco; só com revisão de segurança.
- **migra-cli**: comando de linha sobre `migra`. Confirmar se já não é coberto por `migra`.
- **orm-leve** e **ofsweb-app**: frameworks. Só depois que as bibliotecas base estiverem estáveis.
- **logica**, **atores**, **reativo**, **genericos**, **dados-orientado (ECS)**, **declarativo-regras**: paradigmas. Cada um precisa de confirmação de que a linguagem suporta o que usa.

## Compromisso pendente (fora desta lista)

Resolvido em 2026-12-14: o mantenedor confirmou a licença Apache 2.0 do `compressao`. O trecho portado do
MOON (`core/image.ofs`) tem a autorização do autor citada em `NOTICE` e no README do pacote. Os pacotes
`link-codigo` e `compressao` ficam sob Apache 2.0.

## Como escolher a próxima

1. Ligada a algo que já existe e que o usuário já usa (`sqlcli`, `ofsweb`, `cli`).
2. Pequena o suficiente para caber em um ciclo de teste e release.
3. Sem dependência nova de terceiros (a regra do projeto).

Sugestão de início (já implementada): **colecoes**, **cookies-assinados** e **senha** (esta com revisão de segurança). Todas as cinco recomendadas restantes (**fila-trabalhos**, **maquina-estados**, **decimal**, **mqtt** e **etl**) foram implementadas e publicadas em 0.1.0 (releases `quarry-<nome>-0.1.0`).
