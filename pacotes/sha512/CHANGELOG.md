# Changelog — sha512

## 0.1.1 — 2026-12-25

- Tamanho negativo devolve `""`.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: SHA-512 (FIPS 180-4) sobre bytes (`bytes`) e strings (`str`), saída em 128 caracteres hex minúsculos.
- Aritmética em `u64`; `>>` em `u64` verificado como lógico (sem extensão de sinal).
