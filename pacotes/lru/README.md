# lru

Cache LRU de tamanho limitado.

- Código: `lib/`. Entrada: `lib/lru.ofs`.
- Testes: `bash pacotes/lru/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

`lru_nova(cap)`, `lru_coloca(c, chave, valor)`, `lru_pega(c, chave)`, `lru_tem(c, chave)`, `lru_tamanho(c)`. Descarta o item menos usado recentemente.

`lru_pega` devolve `""` para chave ausente, o mesmo valor de uma chave guardada como `""`. Para distinguir, use `lru_tem`. `cap <= 0` nao guarda nada.

## Limites

Busca linear: adequado a centenas de itens.

Licença: Apache 2.0 (`LICENSE`).
