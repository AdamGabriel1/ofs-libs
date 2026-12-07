# lru

Cache LRU de tamanho limitado.

- Código: `lib/`. Entrada: `lib/lru.ofs`.
- Testes: `bash pacotes/lru/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

`lru_nova`, `lru_coloca`, `lru_pega`, `lru_tem`. Descarta o item menos usado recentemente.

## Limites

Busca linear: adequado a centenas de itens.

Licença: Apache 2.0 (`LICENSE`).
