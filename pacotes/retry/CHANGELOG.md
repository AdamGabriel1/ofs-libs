# Changelog

## 0.1.2 — 2026-12-25

- `base_ms` negativo é tratado como 0.

## 0.1.1 — 2026-12-10

- Corrige o backoff em tentativas altas: a espera estourava e ficava negativa (sem pausa). Teto em 2^60.

## 0.1.0

- Primeira versão: Retry com backoff exponencial, jitter e prazo absoluto.
