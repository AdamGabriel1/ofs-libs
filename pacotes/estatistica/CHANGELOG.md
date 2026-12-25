# Changelog

Todas as mudancas notaveis deste pacote. Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## 0.1.1 — 2026-12-25

- Passa a compilar com `ofs build` (tipo `crystal` no lugar de `f64`).

## [0.1.0] - 2026-12-09

### Adicionado

- `media`, `variancia_populacional`, `variancia_amostral`, `desvio_populacional`, `desvio_amostral`.
- `minimo`, `maximo`, `mediana`, `percentil` (interpolacao linear).
- `EstResultado { ok, valor }` para lista vazia e criterios invalidos.
- Suite de testes com valores de referencia calculados a mao.
