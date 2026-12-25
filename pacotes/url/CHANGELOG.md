# Changelog

## 1.0.0 — 2026-12-25

- Primeira versão estável: a API só muda de forma incompatível numa 2.0.

## 0.1.2 — 2026-12-25

- Porta acima de 65535 é recusada.

## 0.1.1 — 2026-12-10

- Decodificação estrita: escapes de controle (`%01`–`%1F`) e `%7F` agora dão erro, em vez de virar lixo ou vazio.
- `url_divide` recusa `@` no host (userinfo como `user@host` era aceito como host).

## 0.1.0

- Primeira versão: Percent-encoding, decodificacao estrita e divisao de URL e query.
