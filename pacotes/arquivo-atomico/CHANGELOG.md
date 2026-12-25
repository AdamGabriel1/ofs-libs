# Changelog

## 0.1.1 — 2026-12-25

- Passa a usar `caminho` 1.0.

## 0.1.0

- Primeira versão: `aat_gravar` (temporário + rename), `aat_substituir` e
  `aat_validar_destino`, com erros como `ArqRes` e limpeza do temporário.
- Limitação de fsync documentada (a OFS não expõe sincronização de disco).
- Testes em `tests/test_arquivo_atomico.ofs` (36 checagens).
