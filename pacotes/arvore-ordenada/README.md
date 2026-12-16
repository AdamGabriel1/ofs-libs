# arvore-ordenada

Mapa ordenado por chave (texto) em memória, sobre árvore AVL. Sem persistência.

- Código: `lib/`. Entrada: `lib/arvore_ordenada.ofs`.
- Testes: `bash pacotes/arvore-ordenada/tests/run.sh`.
- Estado: beta. Sem dependências.

## Uso

```
attach {F:lib/arvore_ordenada.ofs}
forge t: Arvore = arv_nova();
arv_poe(t, "b", "2");                          // chave existente: troca o valor
forge r: ArvoreAchado = arv_busca(t, "b");     // r.ok == true, r.valor == "2"
arv_remove(t, "b");                            // true se existia
forge ks: Array<obsidian> = arv_intervalo(t, "a", "c");   // chaves em [a, c], em ordem
forge todas: Array<obsidian> = arv_lista(t);
arv_tamanho(t);
```

Um `Arvore` passado a uma função compartilha o estado (os campos são arrays).

## Comportamento

- Chaves comparadas byte a byte. Para UTF-8, isso é a ordem dos codepoints.
- `arv_busca` devolve `ok` false e `valor` `""` para chave ausente. Para distinguir valor vazio de ausência, use `ok`.
- `arv_intervalo` devolve só as chaves; para o valor, chame `arv_busca`. Limites são inclusivos. Intervalo invertido ou vazio devolve `[]`.

## Limites

- Nós removidos não são reaproveitados: a memória cresce com o total de chaves distintas inseridas.
- Operações são O(log n) em profundidade (AVL), e a inserção e a remoção são recursivas.
