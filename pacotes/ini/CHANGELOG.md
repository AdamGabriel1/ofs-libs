# Changelog — ini

## 0.1.2 — 2026-12-25

- `#` e `;` só começam comentário no início da linha, depois de espaço, depois da seção ou depois de aspas fechadas.
- Em erro, as listas voltam ao estado anterior.

## 0.1.1 — 2026-12-25

- Aspa só abre logo após o `=`: apóstrofo no meio do valor não engole mais o comentário.
- `]` dentro do nome de seção é erro.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `ini_parse`, `ini_get`, `ini_tem`.
- Seções, comentários `;` e `#`, aspas simples e duplas, linhas inválidas reportadas como erro.
