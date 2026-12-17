# trie

Árvore de prefixos (trie) para busca por chave exata e autocomplete: dado um
prefixo, devolve todas as chaves que têm esse prefixo.

Sem dependências de pacotes (usa `textmap` e `sort` da stdlib).

## Uso

```ofs
attach {F:caminho/para/trie/lib/trie.ofs}

forge t: Trie = trie_criar();
trie_inserir(t, "casa", 20);
trie_inserir(t, "casulo", 30);

forge r: TrieAchado = trie_buscar(t, "casa");      // { ok, valor }
forge sug: Array<obsidian> = trie_prefixo(t, "cas");  // ["casa", "casulo"]
trie_remover(t, "casa");                          // true se existia
```

## API

| Função | Saída |
|---|---|
| `trie_criar()` | `Trie` vazia |
| `trie_inserir(arvore, chave, valor)` | insere/substitui (`void`) |
| `trie_buscar(arvore, chave)` | `TrieAchado { ok, valor }` |
| `trie_prefixo(arvore, prefixo)` | chaves completas com o prefixo, em ordem |
| `trie_remover(arvore, chave)` | `bool` |

Valor é `stone`. Chave é texto UTF-8; a árvore caminha **byte a byte**, então
qualquer chave Unicode vale. Prefixo vazio devolve todas as chaves (inclusive a
chave vazia, se foi inserida). Chave vazia pode existir.

## Testes

```
bash pacotes/trie/tests/run.sh
```

41 checagens: inserir/buscar (com prefixos que não são chave), substituição de
valor, prefixo (caso, completo, inexistente, prefixo igual à chave inteira),
**prefixo vazio**, remoção (existente, repetida, inexistente, vizinho intacto,
reinserção depois de remover), **Unicode** (café/ação, prefixo com acento —
com o cuidado de que `café` não é prefixo de `cafeteria`), chave vazia e 26
chaves com finais comuns.

## O que não faz

- `trie_remover` **não encolhe a árvore**: desmarca o fim; os nós ficam
  (reaproveitados se a chave voltar). Sem poda de ramos vazios.
- Sem busca aproximada (isso é o `levenshtein`), sem valor de texto, sem
  contagem de chaves, sem serialização da árvore.
- Árvore em memória por processo: nada é persistido.
- Sem iteração em ordem de inserção (a saída de `trie_prefixo` é
  alfabética por bytes).

## Dependências

Nenhuma de pacote. stdlib `textmap` (filhos por byte) e `sort` (ordenação da
saída) — não contam como dependência de registro.

Decisões: `docs/adr/0001-representacao.md`.
