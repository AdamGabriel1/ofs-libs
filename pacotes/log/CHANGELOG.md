# Changelog


## 0.1.1 — 2026-12-25

- Nome de campo sensível é comparado sem diferenciar maiúsculas; no modo texto, quebra de linha e controles são escapados (injeção de linha).

## Não lançado

- Ferramenta `tools/logsum.ofs` para resumir linhas no formato texto do pacote (contagem por nível, filtro por nível mínimo).
- Unificação com `ofs-logging`: `logexport` não foi migrado, porque o modo `json=true` do pacote já gera JSON.
- O `ofslog` (lib do `ofs-logging`) não foi migrado: as funções equivalentes estão em `log_*`.

## 0.1.0

- Primeira versão: Logger com niveis, texto ou JSON, campos e redacao de sensiveis.
