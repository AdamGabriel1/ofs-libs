# colecoes

Fila FIFO, pilha LIFO e conjunto sobre arrays, para `stone` (inteiro) e `obsidian` (texto).

- Código: `lib/`. Entrada: `lib/colecoes.ofs`.
- Testes: `bash pacotes/colecoes/tests/run.sh`.
- Estado: beta. Sem dependências.

## Uso

```
attach {F:lib/colecoes.ofs}
forge f: FilaStone = colecoes.fila_nova_stone();
colecoes.fila_push_stone(f, 5);
forge t: ItemStone = colecoes.fila_pop_stone(f);   // t.ok == true, t.valor == 5
forge p: Array<stone> = colecoes.pilha_nova_stone();
colecoes.pilha_push_stone(p, 5);
forge s: Array<stone> = colecoes.conjunto_novo_stone();
forge novo: bool = colecoes.conjunto_adiciona_stone(s, 5);   // false se ja existe
```

Coleções são passadas por referência e mutadas no lugar.

## Erro em coleção vazia

`fila_pop_*` e `pilha_pop_*` devolvem `ItemStone` ou `ItemObsidian` (`ok: bool`, `valor`). Em coleção vazia, `ok` é `false` e `valor` é `0` ou `""`. Verifique `ok` antes de usar `valor`.

## Limites

- Fila usa índice de cabeça: o array cresce com o total enfileirado, não com o tamanho atual.
- Conjunto é busca linear (O(n) por inserção).
- Conjunto não tem remoção por enquanto.

## Tipos suportados

Só `stone` e `obsidian`. OFS ainda não tem genéricos, então cada tipo tem sua família de funções, como em `heap.ofs`. Para outro tipo, copie um bloco `---- ... ----` de `lib/colecoes.ofs`, troque o tipo e crie um monolith de item próprio (por exemplo `ItemCrystal`).
