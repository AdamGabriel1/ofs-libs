# quadtree

Guarda pontos no plano e acha depressa os que estão em um retângulo ou o mais próximo de um lugar.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {quadtree}`.

```ofs
attach {F:../lib/quadtree.ofs}

core main() {
    forge q: Quadtree = qt_nova(0.0, 0.0, 1000.0);
    qt_poe(q, 10.0, 20.0);      // ponto 0
    qt_poe(q, 500.0, 500.0);    // ponto 1
    echo(qt_proximo(q, 480.0, 510.0));                                // 1
    echo(ofs_array_len(qt_retangulo(q, 0.0, 0.0, 100.0, 100.0)));     // 1
}
```

## API

| Função | O que faz |
|---|---|
| `qt_nova(x: crystal, y: crystal, lado: crystal) -> Quadtree` | Indice para pontos com `x` <= px < x + lado e `y` <= py < y + lado. |
| `qt_poe(q: Quadtree, x: crystal, y: crystal) -> stone` | Inclui um ponto e devolve o numero dele (0, 1, 2...), usado nas buscas. -1 se estiver fora da area. |
| `qt_retangulo(q: Quadtree, x0: crystal, y0: crystal, x1: crystal, y1: crystal) -> Array<stone>` | Numeros dos pontos dentro do retangulo, com as bordas, sem ordem definida. |
| `qt_proximo(q: Quadtree, x: crystal, y: crystal) -> stone` | Numero do ponto mais proximo, ou -1 se nao houver pontos. O lugar buscado pode ficar fora da area. |

Tipos:

```ofs
monolith Quadtree { x: Array<crystal>  y: Array<crystal>  lado: Array<crystal>  filho: Array<stone>  lista: Array<stone>  qtd: Array<stone>  px: Array<crystal>  py: Array<crystal>  prox: Array<stone> }
```

## Limites

- A área é fixa na criação e os pontos não podem ser removidos.
- O plano é reto: para latitude e longitude em distâncias grandes, use `geo`.

## Testes

```bash
bash pacotes/quadtree/tests/run.sh
```

## Dependências

Nenhum outro pacote.
