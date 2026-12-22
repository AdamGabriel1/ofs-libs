# Índice de ADRs

Decisões de desenho de cada pacote. Cada ADR fica na pasta `docs/adr/` do próprio pacote.

| Pacote | ADR | Assunto |
|---|---|---|
| `declarativo-regras` | [0006-paradigma-declarativo-regras](0006-paradigma-declarativo-regras.md) | Prova, com `ofs build`, de que a linguagem suporta regras declarativas |
| `declarativo-regras` | [0001-desenho](../../pacotes/declarativo-regras/docs/adr/0001-desenho.md) | Desenho do pacote declarativo-regras |
| `dados-orientado` | [0005-paradigma-dados-orientado](0005-paradigma-dados-orientado.md) | Prova, com `ofs build`, de que a linguagem suporta orientação a dados (ECS) |
| `dados-orientado` | [0001-desenho](../../pacotes/dados-orientado/docs/adr/0001-desenho.md) | Desenho do pacote dados-orientado |
| `genericos` | [0004-paradigma-genericos](0004-paradigma-genericos.md) | Prova, com `ofs build`, de que a linguagem suporta genéricos |
| `genericos` | [0001-desenho](../../pacotes/genericos/docs/adr/0001-desenho.md) | Desenho do pacote genericos |
| `reativo` | [0003-paradigma-reativo](0003-paradigma-reativo.md) | Prova, com `ofs build`, de que a linguagem suporta reativo |
| `reativo` | [0001-desenho](../../pacotes/reativo/docs/adr/0001-desenho.md) | Desenho do pacote reativo |
| `atores` | [0002-paradigma-atores](0002-paradigma-atores.md) | Prova, com `ofs build`, de que a linguagem suporta atores |
| `atores` | [0001-desenho](../../pacotes/atores/docs/adr/0001-desenho.md) | Desenho do pacote atores |
| `compressao` | [0001-desenho-compressao](../../pacotes/compressao/docs/adr/0001-desenho-compressao.md) | Desenho de DEFLATE, zlib, gzip, Adler-32 e CRC-32 (código portado do MOON, licença Apache 2.0 autorizada pelo autor na PR #1) |
| `pcombinator` | [0001-desenho-pcombinator](../../pacotes/pcombinator/docs/adr/0001-desenho-pcombinator.md) | Desenho dos parser combinators |
| `redis` | [0001-desenho-redis](../../pacotes/redis/docs/adr/0001-desenho-redis.md) | Cliente RESP2 e servidor falso dos testes |
| `websocket` | [0001-desenho-websocket](../../pacotes/websocket/docs/adr/0001-desenho-websocket.md) | Servidor e cliente WebSocket (RFC 6455) |
| `caminho` | [0001-escopo](../../pacotes/caminho/docs/adr/0001-escopo.md) | Escopo da biblioteca caminho |
| `processo` | [0001-escopo](../../pacotes/processo/docs/adr/0001-escopo.md) | Escopo do pacote processo |
| `hex` | [0001-escopo-hex](../../pacotes/hex/docs/adr/0001-escopo-hex.md) | Escopo do pacote hex |
| `levenshtein` | [0001-escopo](../../pacotes/levenshtein/docs/adr/0001-escopo.md) | Escopo do levenshtein |
| `random` | [0001-fonte-de-entropia](../../pacotes/random/docs/adr/0001-fonte-de-entropia.md) | Fonte de entropia |
| `texto-unicode` | [0001-escopo](../../pacotes/texto-unicode/docs/adr/0001-escopo.md) | Escopo do texto-unicode |
| `multipart` | [0001-escopo](../../pacotes/multipart/docs/adr/0001-escopo.md) | Escopo do parser multipart |
| `tabela` | [0001-escopo-tabela](../../pacotes/tabela/docs/adr/0001-escopo-tabela.md) | Escopo da biblioteca tabela |
| `yaml` | [0001-escopo-subconjunto](../../pacotes/yaml/docs/adr/0001-escopo-subconjunto.md) | Escopo do subconjunto de YAML |
| `env` | [0001-escopo-env](../../pacotes/env/docs/adr/0001-escopo-env.md) | Escopo da biblioteca env |
| `estatistica` | [0001-escopo](../../pacotes/estatistica/docs/adr/0001-escopo.md) | Escopo do pacote estatistica |
| `diff` | [0001-escopo](../../pacotes/diff/docs/adr/0001-escopo.md) | Escopo do pacote diff |
| `msgpack` | [0001-escopo](../../pacotes/msgpack/docs/adr/0001-escopo.md) | Escopo do msgpack 0.1.0 |
| `tar` | [0001-escopo](../../pacotes/tar/docs/adr/0001-escopo.md) | Escopo da biblioteca tar |
| `sqlite` | [0001-escopo-sqlite](../../pacotes/sqlite/docs/adr/0001-escopo-sqlite.md) | Escopo do pacote sqlite |
| `static` | [0001-escopo](../../pacotes/static/docs/adr/0001-escopo.md) | Escopo do pacote static |
| `http-cliente` | [0001-escopo](../../pacotes/http-cliente/docs/adr/0001-escopo.md) | Escopo do cliente HTTP |
| `cor-terminal` | [0001-escopo](../../pacotes/cor-terminal/docs/adr/0001-escopo.md) | Escopo da biblioteca cor-terminal |
| `json` | [0001-escopo](../../pacotes/json/docs/adr/0001-escopo.md) | Escopo do pacote json |
| `logica` | [0001-paradigma-logica](0001-paradigma-logica.md) | Prova, com `ofs build`, de que a linguagem suporta programação em lógica |
| `logica` | [0001-desenho](../../pacotes/logica/docs/adr/0001-desenho.md) | Desenho do pacote logica |

Para uma decisão nova, crie `pacotes/<nome>/docs/adr/NNNN-titulo.md` e acrescente a linha aqui.
