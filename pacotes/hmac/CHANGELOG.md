# Changelog

## 1.0.0 — 2026-12-25

- Primeira versão estável: a API só muda de forma incompatível numa 2.0.
- Passa a usar `codificacao` 1.0.

## 0.1.1 — 2026-12-25

- Depende de `codificacao ^0.2.0`. Com `^0.1.0`, o Quarry acusava conflito ao instalar junto de pacotes que pedem a 0.2.
- Novas `hmac_sha256_bytes`, `hmac_sha256_raw` e `sha256_raw`, usadas por outros pacotes que declaram `hmac = ^0.1.0`.

## 0.1.0

- Primeira versão: HMAC-SHA256 (RFC 2104) sobre o sha256 da stdlib.
