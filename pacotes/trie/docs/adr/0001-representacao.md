# ADR 0001: nós em listas chatas e filhos por textmap

## Status

Aceito.

## Contexto

O pedido cobria criar/inserir/buscar/prefixo/remover com "caracteres Unicode".
O repositório tem padrão de árvores em listas chatas indexadas por id
(`arvore-ordenada`, `grafo`). Monolith dentro de `Array` devolve cópia, então
"nós" como registros soltos atrapalham a mutação.

## Decisão

- Nós como índice (`stone`) em `Trie.fim/valor/mapa` — o padrão da casa.
- Filhos de cada nó num `textmap` (stdlib): chave é o byte como texto, valor
  é o id do filho. Percorrer byte a byte faz qualquer chave UTF-8 funcionar
  sem tabela de code points.
- `trie_remover` só desmarca o fim: poda de ramos vazios exigiria caminho de
  volta pai a pai; o custo de manter nós é pequeno e a semântica pública
  (buscar/prefixo) é idêntica. Documentado no README.
- `trie_prefixo` coleta por DFS e ordena com `sort.obsidians` — saída
  alfabética por bytes, determinística.

## Consequências

- Árvore que só cresce (memória) até haver poda — aceitável para dicionários
  de autocomplete.
- Se precisar de remoção com liberação, a poda entra numa revisão futura sem
  mudança de API.
