# Changelog — semver

## 0.1.3 — 2026-12-25

- Pré-lançamento só entra em faixa que cite pré-lançamento da mesma versão.

## 0.1.2 — 2026-12-25

- Número com mais de 18 dígitos é inválido (antes estourava o inteiro de 64 bits).

## 0.1.1 — 2026-12-10

- Rejeita versões inválidas: número com zero à esquerda (`01.2.3`), identificador de pre-release vazio (`1.0.0-01`, `1.0.0-a..b`, `1.0.0-a.`) e build vazio (`1.2.3+`).

## 0.1.0 — 2026-12-07 (beta)

- Primeira versão.
- Pre-release comparado identificador por identificador, conforme a especificação semver.
