# heap

Fila de prioridade binária mínima (min-heap) sobre `Array<stone>`.

- Código: `lib/`. Entrada: `lib/heap.ofs`.
- Testes: `bash pacotes/heap/tests/run.sh`.
- Estado: beta. Sem dependências.

## Uso

```
attach {F:lib/heap.ofs}
forge h: Array<stone> = heap.new_stone();
heap.push_stone(h, 5);
heap.push_stone(h, 3);
forge t: HeapTopo = heap.pop_stone(h);   // t.ok == true, t.valor == 3
forge p: HeapTopo = heap.peek_stone(h);  // olha sem remover
forge n: stone = heap.len_stone(h);
```

O array é a própria heap: passe por referência e ela é mutada no lugar.

## Erro em heap vazia

`pop_stone` e `peek_stone` devolvem `HeapTopo { ok: bool, valor: stone }`. Em heap vazia, `ok` é `false` e `valor` é `0`. Verifique `ok` antes de usar `valor`.

## Tipos suportados

Só `stone` existe por ora. OFS ainda não tem genéricos, então cada tipo tem sua própria família de funções, como em `sort.ofs`.

Para adicionar outro tipo (por exemplo `crystal`):

1. Copie o bloco `// ---- stone ----` de `lib/heap.ofs`.
2. Troque o nome das funções `*_stone` por `*_crystal`, e o tipo `stone` por `crystal` nas assinaturas e variáveis.
3. Se o tipo não tiver `<` nativo, troque as comparações por uma função de comparação.
4. Adicione um caso em `tests/test_heap.ofs`.

`HeapTopo` guarda `valor: stone`. Para outro tipo, crie outro monolith (por exemplo `HeapTopoCrystal`).

Licença: Apache 2.0 (`LICENSE`).
