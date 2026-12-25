# Changelog — proptest

## 0.1.1 — 2026-12-25

- `random` declarado em `[deps]`: o código já usava o pacote, mas o Quarry não o instalava junto.
- `proptest_lista` (com encolhimento) e saída JSON com `proptest_json(true)`.

## Não lançado

- Saída JSON nas falhas: `proptest_json(true)`. Desligada por padrão, então o texto continua igual.
- Unificação com `ofs-proptest-shrink`: a API `ofsprop` (`start`, `int_in`, `text`, `check`, `report`) não foi migrada. Use `proptest_inteiro`, `proptest_texto` e `proptest_lista`.
- Encolhimento de listas: `pt_encolhe_lista` e `proptest_lista`, pela mesma busca de prefixo usada para texto.

## 0.1.0 — 2026-12-15 (beta)

- Primeira versão: propriedades sobre inteiros e textos, geradores com semente, encolhimento de inteiro e texto.
