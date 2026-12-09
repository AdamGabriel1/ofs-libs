# Ideias de novas bibliotecas

Lista de bibliotecas que ainda não existem no Quarry. Não é compromisso: cada ideia precisa de
pedido, escopo e testes antes de virar pacote (ver `docs/PROCESSO-DE-RELEASE.md`).

Data: 2026-12-09.

Já existem (não repetir): regex, pcombinator, ofsweb, websocket, redis, codificacao, semver, toml,
ofstest, templates, lru, cli, url, csv, log, retry, uuid, ratelimit, jwt, hmac, migra, datas, glob,
slug, heap, ini, sha512, markdown, cron, oop, compressao, sqlcli, docsite.

## Formatos de dados

- **json**: leitura e escrita de JSON com erros de posição. Base para APIs e configuração.
- **yaml**: subconjunto de YAML (mapas, listas, escalares). Complementa toml e ini.
- **base64 / hex**: codificação e decodificação. Pequeno, usado por jwt e hmac.
- **msgpack**: serialização binária compacta, útil com redis e websocket.

## Rede e web

- **http-cliente**: cliente HTTP/1.1 com timeout e redirecionamento. Hoje não há cliente HTTP no conjunto.
- **multipart**: parser de `multipart/form-data` para o ofsweb (upload de arquivos).
- **cookies-sessao**: cookies assinados e sessão para o ofsweb. Depende de hmac e ofsweb.
- **static**: servir arquivos estáticos com `Content-Type` e cache para o ofsweb.
- **mqtt**: cliente MQTT 3.1.1, para IoT, junto com websocket.

## Banco de dados

- **sqlite**: cliente para SQLite. Complementa sqlcli para uso local e testes.
- **postgres**: cliente de wire protocol. Depende de sqlcli para a interface comum.
- **migra-cli**: comando de linha de comando sobre migra (aplicar, reverter, listar). Depende de cli e migra.

## Segurança e criptografia

- **senha**: hash de senha com PBKDF2 ou scrypt, sobre hmac e sha512. Precisa de revisão de segurança.
- **aead**: criptografia autenticada (AES-GCM ou ChaCha20-Poly1305). Alto risco: só com revisão do security.
- **random**: gerador de bytes aleatórios seguro e tokens. Pequeno e útil para jwt e sessão.

## Texto e utilitários

- **diff**: diferença entre textos e linhas (algoritmo Myers). Útil para ofstest e docsite.
- **levenshtein**: distância de edição e busca aproximada. Pequeno.
- **texto-unicode**: normalização e contagem de caracteres UTF-8. Base para csv e markdown.
- **tabela**: impressão de tabelas alinhadas no terminal. Usa cli.
- **cor-terminal**: cores e estilos ANSI. Usada por cli e log.

## Sistema e arquivos

- **caminho**: manipulação de caminhos (juntar, normalizar, extensão). Base para glob e migra.
- **processo**: executar comandos externos com captura de saída e tempo limite.
- **tar**: leitura e escrita de tar. Complementa compressao e a empacotagem do Quarry.
- **observa-arquivos**: observar mudanças em arquivos, para watch e recarga em desenvolvimento.
- **env**: carregar variáveis de `.env` com precedência clara. Complementa toml e ini.

## Matemática e dados

- **estatistica**: média, desvio, percentis. Pequeno, útil para performance e logs.
- **data-hora-fuso**: fusos horários. Estender datas, que hoje cobre o básico.
- **fracao / decimal**: aritmética exata para valores monetários. Alto cuidado: dinheiro não usa float.

## Frameworks

Frameworks montam uma forma de trabalhar sobre bibliotecas. Só valem depois que as bibliotecas
base (ofsweb, cli, sqlcli, migra) estiverem estáveis.

- **ofsweb-app**: framework web completo sobre o ofsweb: rotas com parâmetros, middleware, erros padronizados e um modo de desenvolvimento. Evolui o MVP atual.
- **orm-leve**: mapeamento simples de tabelas para registros, sobre sqlcli. Sem relacionamentos automáticos no começo.
- **fila-trabalhos**: fila de tarefas com trabalhadores, tentativas (retry) e agendamento (cron). Junta retry, cron e redis.
- **etl**: pipeline de extração, transformação e carga em etapas declaradas. Usa csv, json e sqlcli.
- **ssg**: gerador de sites estáticos a partir de markdown e templates. Evolui docsite.
- **testes-bdd**: escrita de testes em linguagem natural sobre ofstest.
- **automacao-cli**: aplicação de linha de comando completa (subcomandos, ajuda, configuração) sobre cli e toml.

## Outros paradigmas (além de POO)

Hoje o repositório tem `oop`. Os paradigmas abaixo podem virar pacotes próprios. Cada um precisa de
confirmação de que a linguagem OFS suporta o que a biblioteca usa (funções de primeira classe,
closures, corrotinas etc.) antes de começar.

- **funcional**: `mapear`, `filtrar`, `reduzir`, composição de funções e funções parciais. Sem efeitos colaterais nas funções da biblioteca.
- **imutavel**: estruturas imutáveis (lista, mapa, registro) com operações que devolvem cópias. Base para o paradigma funcional e para testes mais previsíveis.
- **logica**: programação lógica com fatos, regras e unificação, no estilo Prolog. Útil para validação declarativa e regras de negócio.
- **atores**: processos isolados que trocam mensagens por caixa de correio. Base para fila-trabalhos e websocket.
- **reativo**: fluxos de eventos com operadores (filtrar, agrupar por tempo, combinar). Usa a ideia de streams de forma enxuta.
- **eventos**: emissor e assinante de eventos, com ordem e cancelamento de inscrição. Pequeno, usado por log e websocket.
- **maquina-estados**: máquinas de estado declaradas em tabela de transições, com validação de transições inválidas. Útil para pedidos, conexões e protocolos.
- **genericos**: contêineres e algoritmos parametrizados por tipo ou por função de comparação. Complementa heap e lru.
- **dados-orientado (ECS)**: entidades como identificadores e componentes em tabelas, com sistemas que processam lotes. Útil para jogos e simulações.
- **declarativo-regras**: regras condicionais avaliadas sobre dados, com explicação do resultado. Parecido com lógica, mais simples.

## Como escolher a próxima

1. Ligada a algo que já existe e que o usuário já usa (sqlcli, ofsweb, cli).
2. Pequena o suficiente para caber em um ciclo de teste e release.
3. Sem dependência nova de terceiros (a regra do projeto).

Sugestão de início: **json**, **base64**, **caminho** e **random**. São pequenas, sem risco alto e
destravam outras (jwt, glob, migra e sessão).
