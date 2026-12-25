# Changelog — codificacao

## 1.0.0 — 2026-12-25

- Primeira versão estável: a API só muda de forma incompatível numa 2.0.

## 0.2.0 — 2026-12-12 (beta)

- Restaurada a assinatura original de `cod_b64_decode(s, out)` (2 argumentos, sem checagem de cap) e de `cod_sha1(data, len, out)` / `cod_sha1_hex(s)` (retorno void / obsidian), para não quebrar chamadores.
- Novo: `cod_b64_decode_cap(s, out, cap)` com a checagem de capacidade (-1 se `cap` for pequeno demais).
- Novo: `cod_sha1_seguro(data, len, out)` devolve 0, ou -1 se faltar memória.
- Removidos código morto (`attach` e `extern` não usados) em `cod_sha1.ofs` e `cod_base64.ofs`.

## 0.1.0 — 2026-12-07 (beta)

- Primeira versão.
