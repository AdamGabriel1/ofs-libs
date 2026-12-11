# Changelog

## 0.1.1 — 2026-12-10

- Decodificação estrita: escapes de controle (`%01`–`%1F`) e `%7F` agora dão erro, em vez de virar lixo ou vazio.
- `url_divide` recusa `@` no host (userinfo como `user@host` era aceito como host).

## 0.1.0

- Primeira versão: Percent-encoding, decodificacao estrita e divisao de URL e query.
