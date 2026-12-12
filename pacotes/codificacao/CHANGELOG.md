# Changelog — codificacao

## Não lançado

- `cod_b64_decode` recebe `cap` (tamanho de `out`) e devolve -1 se for pequeno demais.
- `cod_sha1` devolve 0 ou -1 (falta de memória); `cod_sha1_hex` devolve "" nesse caso.
- Removidos código morto (`attach` e `extern` não usados) em `cod_sha1.ofs` e `cod_base64.ofs`.

## 0.1.0 — 2026-12-07 (beta)

- Primeira versão.
