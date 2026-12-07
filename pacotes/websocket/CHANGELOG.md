# Changelog — websocket

Formato: versão, data e o que mudou. Versões publicadas no registro do Quarry em `registry.json`.

## 0.1.0 — 2026-12-07 (beta)

- Primeira publicação no registro do Quarry.

## Não publicado — próxima versão

- Base64, SHA-1 e helpers de bytes saem do pacote e vêm de `codificacao` (`attach {codificacao}`).
- `ws_accept_key` fica em `lib/ws_aceite.ofs`.
- Para publicar: `ofs.claim` precisa de `[deps] codificacao = ^0.1.0` e versão nova (0.2.0), e `codificacao` precisa estar no registro antes.
