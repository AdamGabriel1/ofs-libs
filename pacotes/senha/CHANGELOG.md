# Changelog

## 0.1.2 — 2026-12-25

- Passa a usar `hmac`, `codificacao` 1.0.

## 0.1.1 — 2026-12-25

- Depende de `codificacao ^0.2.0`. Com `^0.1.0`, o Quarry acusava conflito ao instalar junto de pacotes que pedem a 0.2.

## 0.1.0 (2026-12-15)

- Primeira versão: PBKDF2-HMAC-SHA256 (RFC 8018) com piso de 600000 iterações e sal de 16 bytes; HMAC sobre bytes crus, sem alocação de strings por iteração.
