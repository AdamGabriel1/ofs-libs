# grafo

Grafo dirigido com vértices nomeados e arestas com peso: BFS, DFS, caminho mais curto (Dijkstra) e ordenação topológica.

- Código: `lib/`. Entrada: `lib/grafo.ofs`.
- Testes: `bash pacotes/grafo/tests/run.sh`.
- Estado: beta, ainda não publicado no registro. Sem dependências.

## Uso

```
attach {F:lib/grafo.ofs}
forge g: Grafo = grafo_nova();
grafo_adiciona_vertice(g, "A");
grafo_adiciona_vertice(g, "B");
grafo_adiciona_aresta(g, "A", "B", 3);            // 0 = gravou; 1 = vértice desconhecido
forge c: ResultadoCaminho = grafo_caminho_mais_curto(g, "A", "B");   // c.custo == 3, c.vertices == [A, B]
```

Funções:

| Função | Devolve |
|---|---|
| `grafo_nova()` | `Grafo` vazio |
| `grafo_adiciona_vertice(g, nome)` | `bool`; `false` se o vértice já existe |
| `grafo_tem_vertice(g, nome)` | `bool` |
| `grafo_adiciona_aresta(g, de, para, peso)` | `stone`; `0` gravou, `1` vértice desconhecido |
| `grafo_bfs(g, inicio)` | `ResultadoLista` (`itens` na ordem de visita) |
| `grafo_dfs(g, inicio)` | `ResultadoLista` (busca iterativa) |
| `grafo_caminho_mais_curto(g, origem, destino)` | `ResultadoCaminho` (`custo`, `vertices`) |
| `grafo_ordem_topologica(g)` | `ResultadoLista` (`itens` em ordem topológica) |

## Erro

Todo resultado tem `ok: bool` e `erro: stone`. Verifique `ok` antes de usar os dados.

| `erro` | Significado |
|---|---|
| 0 | sem erro |
| 1 | vértice desconhecido (início, origem, destino ou extremo de aresta) |
| 2 | peso negativo: `grafo_caminho_mais_curto` recusa o grafo |
| 3 | ciclo: `grafo_ordem_topologica` recusa o grafo |
| 4 | sem caminho entre origem e destino |

Pesos negativos são aceitos em `grafo_adiciona_aresta` e só falham na consulta de caminho mais curto.

## Limites

- Busca linear por vértice e por aresta. Dijkstra é O(V²). Adequado a alguns milhares de vértices.
- Sem remoção de vértices ou arestas.
- Sem genéricos: rótulos são `obsidian` e pesos são `stone`.

Licença: Apache 2.0 (`LICENSE`).
