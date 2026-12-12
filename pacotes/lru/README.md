# lru

Cache LRU de tamanho limitado.

- Código: `lib/`. Entrada: `lib/lru.ofs`.
- Testes: `bash pacotes/lru/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

`lru_nova(cap)`, `lru_coloca(c, chave, valor)`, `lru_pega(c, chave)`, `lru_tem(c, chave)`, `lru_tamanho(c)`. Descarta o item menos usado recentemente.

`lru_pega` devolve `""` para chave ausente, o mesmo valor de uma chave guardada como `""`. Para distinguir, use `lru_tem`. `cap <= 0` nao guarda nada.

`lru_coloca` com chave ja existente troca o valor e a marca como usada agora, sem despejar ninguem. `lru_pega` marca a chave como usada; `lru_tem` e `lru_tamanho` nao mexem na ordem de uso. O despejo escolhe a entrada com a marca de uso mais antiga.

Um `Lru` passado a uma funcao compartilha o estado, porque as entradas sao arrays. O campo `cap` (escalar) e copiado.

## Limites

Busca linear: adequado a centenas de itens.

Licença: Apache 2.0 (`LICENSE`).
