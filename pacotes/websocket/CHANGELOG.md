# Changelog — websocket

Formato: versão, data e o que mudou. Versões publicadas no registro do Quarry em `registry.json`.

## 0.2.2 — 2026-12-25

- Passa a usar `codificacao`, `ofsweb` 1.0.

## 0.2.1 — 2026-12-25

- Depende de `codificacao ^0.2.0`. Com `^0.1.0`, o Quarry acusava conflito ao instalar junto de pacotes que pedem a 0.2.
- `ws_path_valido`: o cliente recusa caminho com controle ou espaço, que permitiria injetar cabeçalhos.
- Servidor: Close com payload de 1 byte vira erro 1002 (RFC 6455 5.5.1); erro repetido de `accept` faz pausa em vez de girar a CPU; chave do handshake é decodificada com limite de 32 bytes.

## 0.1.0 — 2026-12-07 (beta)

- Primeira publicação no registro do Quarry.

## 0.2.0 — 2026-12-07 (beta)

- Base64, SHA-1 e helpers de bytes saem do pacote e vêm de `codificacao` (`attach {codificacao}`).
- `ws_accept_key` fica em `lib/ws_aceite.ofs`.
- Para publicar: `ofs.claim` precisa de `[deps] codificacao = ^0.1.0` e versão nova (0.2.0), e `codificacao` precisa estar no registro antes.
