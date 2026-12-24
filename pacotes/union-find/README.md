# union-find

Conjuntos disjuntos: junta grupos e responde se dois elementos estão no mesmo. Serve para componentes de grafo, detecção de ciclo e agrupamento.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {union_find}`.

```ofs
attach {F:../lib/union_find.ofs}

core main() {
    forge u: UnionFind = uf_novo(4);
    uf_une(u, 0, 1);
    uf_une(u, 2, 3);
    echo(uf_juntos(u, 0, 1));    // true
    echo(uf_juntos(u, 1, 2));    // false
    echo(uf_grupos(u));          // 2
}
```

## API

| Função | O que faz |
|---|---|
| `uf_novo(n: stone) -> UnionFind` | `n` elementos, cada um no seu proprio grupo. |
| `uf_adiciona(u: UnionFind) -> stone` | Cria mais um elemento, sozinho no grupo, e devolve o numero dele. |
| `uf_acha(u: UnionFind, x: stone) -> stone` | Representante do grupo de `x`. Dois elementos do mesmo grupo tem o mesmo representante. |
| `uf_une(u: UnionFind, a: stone, b: stone) -> bool` | Junta os grupos de `a` e `b`. Devolve false se ja eram o mesmo grupo (em um grafo, a aresta fecharia um ciclo). |
| `uf_juntos(u: UnionFind, a: stone, b: stone) -> bool` | `a` e `b` estao no mesmo grupo? |
| `uf_tamanho(u: UnionFind, x: stone) -> stone` | Quantos elementos ha no grupo de `x`. |
| `uf_grupos(u: UnionFind) -> stone` | Quantos grupos existem. |

Tipos:

```ofs
monolith UnionFind { pai: Array<stone>  tam: Array<stone>  grupos: stone }
```

## Limites

- Não dá para separar elementos já unidos.
- Os elementos são números de 0 a n-1; para outros tipos, guarde a correspondência em um `Map`.

## Testes

```bash
bash pacotes/union-find/tests/run.sh
```

## Dependências

Nenhum outro pacote.
