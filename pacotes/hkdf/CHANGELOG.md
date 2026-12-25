# Changelog

## 0.1.1 — 2026-12-25

- Passa a usar `hmac` 1.0.

## 0.1.0

- Primeira versão: `hkdf_extract`, `hkdf_expand` e `hkdf_derive` sobre
  HMAC-SHA-256, com saída em hex e `quake` com mensagem clara em parâmetro
  inválido.
- Testes em `tests/test_hkdf.ofs` (18 checagens) com os vetores oficiais da
  RFC 5869 (casos 1, 2 e 3 do Apendice A).
