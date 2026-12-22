# caminho-minimo

Caminho de menor custo com fila de prioridade, Dijkstra e A*, sobre o `Grafo` do pacote `grafo`. O `grafo` já traz um Dijkstra O(V²); use este quando houver muitos vértices ou muitas buscas no mesmo grafo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {caminho_minimo}`.

```ofs
attach {F:../lib/caminho_minimo.ofs}

core main() {
    forge g: Grafo = grafo_nova();
    grafo_adiciona_vertice(g, "casa"); grafo_adiciona_vertice(g, "praca"); grafo_adiciona_vertice(g, "trabalho");
    grafo_adiciona_aresta(g, "casa", "trabalho", 10);
    grafo_adiciona_aresta(g, "casa", "praca", 3);
    grafo_adiciona_aresta(g, "praca", "trabalho", 4);
    forge rede: CamRede = cam_compila(g);
    forge c: CamRes = cam_dijkstra(rede, "casa", "trabalho");
    echo(c.custo);                                   // 7
    cycle (v in c.vertices) { echo(v); }             // casa, praca, trabalho
    // A*: a estimativa vem de quem conhece o problema (distancia em linha reta, por exemplo)
    echo(cam_a_estrela(rede, "casa", "trabalho", geode (v: obsidian) -> stone { return 0; }).custo);
}
```

## API

| Função | O que faz |
|---|---|
| `cam_compila(g: Grafo) -> CamRede` | Prepara o grafo para buscas. ok=false com erro 2 se houver peso negativo. Mudancas feitas no grafo depois disso nao aparecem. |
| `cam_a_estrela(r: CamRede, origem: obsidian, destino: obsidian, h: vein(obsidian) -> stone) -> CamRes` | A*: igual ao Dijkstra, guiado por `h(vertice)`, uma estimativa do custo ate o destino. O caminho so e garantidamente minimo se `h` nunca passar do custo real; estimativa negativa vale 0. |
| `cam_dijkstra(r: CamRede, origem: obsidian, destino: obsidian) -> CamRes` | Caminho de menor custo entre dois vertices (Dijkstra). `visitados` conta os vertices fechados na busca. |
| `cam_distancias(r: CamRede, origem: obsidian) -> CamDist` | Menor custo da origem ate cada vertice; -1 nos inalcancaveis. `nomes` e `custos` andam juntos. |

Tipos:

```ofs
monolith CamRede { ok: bool  erro: stone  nomes: Array<obsidian>  inicio: Array<stone>  destino: Array<stone>  peso: Array<stone> }
monolith CamRes { ok: bool  erro: stone  custo: stone  vertices: Array<obsidian>  visitados: stone }
monolith CamDist { ok: bool  erro: stone  nomes: Array<obsidian>  custos: Array<stone> }
monolith _CamHeap { chave: Array<stone>  no: Array<stone> }
```

## Limites

- Pesos inteiros não negativos.
- No A*, a estimativa que passa do custo real pode dar um caminho pior.

## Testes

```bash
bash pacotes/caminho-minimo/tests/run.sh
```

## Dependências

Pacotes: `grafo`.
