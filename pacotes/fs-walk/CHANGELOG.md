# Changelog

## 0.1.1 — 2026-12-25

- Passa a usar `caminho` 1.0.

## 0.1.0

- Primeira versão: `fsw_listar`, `fsw_arquivos`, `fsw_diretorios` e
  `fsw_tamanho_total` com `FswOpcoes` (incluir, excluir, profundidade máxima).
- Classificação por `d_type` do `readdir` (pasta desce, link nunca é seguido).
- Testes em `tests/test_fs_walk.ofs` (51 checagens, com link simbólico e
  pasta sem permissão na fixture do `run.sh`).
