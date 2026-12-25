# Changelog

## 0.1.2 — 2026-12-25

- Passa a usar `hmac` 1.0.

## 0.1.1 — 2026-12-25

- Segurança: `exp` com espaço antes do `:` era ignorado, e um token vencido passava. Agora é lido.
- Segredo vazio é recusado ao assinar e ao verificar.
- `exp` não numérico ou com mais de 18 dígitos invalida o token.

## 0.1.0

- Primeira versão: JWT HS256: assina e verifica com HMAC-SHA256, exp e comparacao em tempo constante.
