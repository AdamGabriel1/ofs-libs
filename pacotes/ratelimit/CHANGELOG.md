# Changelog

## 0.1.3 — 2026-12-25

- Recarga fracionária deixa de ser perdida.

## 0.1.2 — 2026-12-25

- Capacidade, taxa ou tamanho inválidos lançam erro.

## 0.1.1 — 2026-12-10

- Corrige a recarga do token bucket: frações de recarga se perdiam quando as chamadas eram mais rápidas que 1/taxa. O relógio só avança quando há ficha inteira.
- README documenta `rl_nova`, `rl_permite` e o comportamento de recarga.

## 0.1.0

- Primeira versão: Token bucket por chave, com estado limitado (usa lru).
