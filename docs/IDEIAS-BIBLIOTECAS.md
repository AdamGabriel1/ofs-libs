# Ideias de novas bibliotecas

Lista de bibliotecas que ainda não existem no repositório. Não é compromisso: cada ideia precisa de
pedido, escopo e testes antes de virar pacote (ver `docs/PROCESSO-DE-RELEASE.md`).

Data: 2026-12-10. Revisada em 2026-12-18 contra `pacotes/` e `catalogo/status.json` (104 pacotes publicados) e em 2026-12-21.

## Já existem (não repetir)

Todos os pacotes de `pacotes/` (104, conferidos contra `catalogo/status.json` em 2026-12-18):

arquivo-atomico, arvore-ordenada, base32, bench, binario, cache-http, caminho, cli, codificacao (inclui base64 e sha1), colecoes, compressao, cookies-assinados, cor-terminal, cors, cron, csrf, csv, datas, decimal, diff, docsite, ed25519, entrada-terminal, env, estatistica, etl, eventos, fila-trabalhos, fixtures, form-urlencoded, frontmatter, fs-walk, glob, grafo, heap, hex, hkdf, hmac, http-cliente, https-cliente, i18n, ini, ip-rede, json, json-resposta, jsonl, jwt, kv-arquivo, levenshtein, link-codigo, log, lru, maquina-estados, markdown, migra, mime-tipos, mqtt, msgpack, multipart, negociacao-http, normalizacao-unicode, oes-odl, ofstest, ofsweb, oop, patch, pcombinator, pdf, processo, progresso, proptest, qrcode, random, ratelimit, redis, regex, retry, schema, semver, senha, sha512, slug, smtp-cliente, snapshot, sqlcli, sqlite, sse, static, tabela, tar, templates, temporario, texto-unicode, tokens, toml, totp, trie, url, uuid, vetores, websocket, xml, yaml, zip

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

## Implementadas em 2026-12-21 (não publicadas)

Todas em 0.1.0, no canal beta, à espera de revisão e release.

Ideias desta lista que estavam descartadas ou sem avaliação (18): aead, postgres, migra-cli, orm-leve, ofsweb-app, logica, atores, reativo, genericos, dados-orientado, declarativo-regras, observa-arquivos, data-hora-fuso, ssg, testes-bdd, automacao-cli, funcional, imutavel.

O que mudou nas que pareciam inviáveis:

- **observa-arquivos** e **data-hora-fuso**: a leitura de metadados e de arquivos binários é feita por chamadas ao sistema, sem `fs.read`.
- **funcional**, **imutavel** e **genericos**: a linguagem tem genéricos e closures (`geode`).
- **ssg**: tem modelos, etiquetas, feed e sitemap; o `docsite` continua só para a documentação dos pacotes.
- **aead**, **chacha20** e **x25519**: usam o OpenSSL do sistema. Precisam de revisão de segurança antes de uso real.
- **postgres**: testado só contra um servidor falso. Falta testar num PostgreSQL de verdade.

Ideias novas (47): ascii85, base58, bigint, blake2, bloom, busca-binaria, busca-texto, caminho-minimo, chacha20, circuit-breaker, complexos, crc, diff-binario, docs-br, feed, feriados-br, flags, fracoes, fuzz, html-sanitizar, iban, ical, id-curto, imagem-png, luhn, matriz, metricas, mock, moeda, numero-extenso, numeros-romanos, ofx, ordenacao, plural-pt, pool-conexoes, radical-pt, rastreio, robots, sequencia-hash, sitemap, sql-construtor, tempo-relativo, tokenizador, ulid, unidades, vcard, x25519.

## Descartada

- **cookies-sessao**: duplicava o `ofsweb`. Substituída por **cookies-assinados**, já publicada.

## Compromisso pendente (fora desta lista)

Resolvido em 2026-12-14: o mantenedor confirmou a licença Apache 2.0 do `compressao`. O trecho portado do
MOON (`core/image.ofs`) tem a autorização do autor citada em `NOTICE` e no README do pacote. Os pacotes
`link-codigo` e `compressao` ficam sob Apache 2.0.

## Como escolher a próxima

1. Ligada a algo que já existe e que o usuário já usa (`sqlcli`, `ofsweb`, `cli`).
2. Pequena o suficiente para caber em um ciclo de teste e release.
3. Sem dependência nova de terceiros (a regra do projeto).

Sugestão de início (já implementada): **colecoes**, **cookies-assinados** e **senha** (esta com revisão de segurança). Todas as cinco recomendadas restantes (**fila-trabalhos**, **maquina-estados**, **decimal**, **mqtt** e **etl**) foram implementadas e publicadas em 0.1.0 (releases `quarry-<nome>-0.1.0`).
