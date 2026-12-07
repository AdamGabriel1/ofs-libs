# Índice de ADRs

Decisões de desenho de cada pacote. Cada ADR fica na pasta `docs/adr/` do próprio pacote.

| Pacote | ADR | Assunto |
|---|---|---|
| `compressao` | [0001-desenho-compressao](../../pacotes/compressao/docs/adr/0001-desenho-compressao.md) | Desenho de DEFLATE, zlib, gzip, Adler-32 e CRC-32 (código portado do MOON, sem licença: fora do registro) |
| `pcombinator` | [0001-desenho-pcombinator](../../pacotes/pcombinator/docs/adr/0001-desenho-pcombinator.md) | Desenho dos parser combinators |
| `redis` | [0001-desenho-redis](../../pacotes/redis/docs/adr/0001-desenho-redis.md) | Cliente RESP2 e servidor falso dos testes |
| `websocket` | [0001-desenho-websocket](../../pacotes/websocket/docs/adr/0001-desenho-websocket.md) | Servidor e cliente WebSocket (RFC 6455) |

Para uma decisão nova, crie `pacotes/<nome>/docs/adr/NNNN-titulo.md` e acrescente a linha aqui.
