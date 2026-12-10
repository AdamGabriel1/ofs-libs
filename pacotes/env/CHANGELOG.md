# Changelog — env

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `.env` com precedência variável do sistema > arquivo, interpolação `${NOME}` de um nível.
- Parser reutilizado de `ini` (`[deps]`). Arquivo ausente devolve zero pares, sem erro.
