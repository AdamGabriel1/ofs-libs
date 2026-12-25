# Changelog — json

## 1.0.0 — 2026-12-25

- `jsonx.parse` recusa aninhamento acima de 256 níveis (configurável).
- Primeira versão estável: a API só muda de forma incompatível numa 2.0.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: camada sobre a stdlib `json.ofs` (namespace `jsonx`).
- `parse` devolve a raiz ou `-1`; `last_error()` diz a mensagem com linha e coluna (coluna em caracteres UTF-8).
- `ler_texto`, `ler_inteiro`, `ler_bool`: leitura de campo com `ok`, `erro` e `valor`. Campo ausente e tipo errado têm mensagem própria.
- `posicao(texto, byte)`: converte byte em linha e coluna.
