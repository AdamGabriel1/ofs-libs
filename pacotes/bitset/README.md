# bitset

Conjunto de números de 0 a n-1 que gasta um bit por número. Serve para marcar visitados, filtrar listas grandes e cruzar conjuntos depressa.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {bitset}`.

```ofs
attach {F:../lib/bitset.ofs}

core main() {
    forge pares: Bitset = bitset_novo(10);
    forge i: stone = 0;
    while (i < 10) { bitset_liga(pares, i); i = i + 2; }
    forge b: Bitset = bitset_novo(10);
    bitset_liga(b, 4); bitset_liga(b, 5);
    echo(bitset_conta(pares));                              // 5
    echo(bitset_proximo(bitset_intersecao(pares, b), 0));   // 4
}
```

## API

| Função | O que faz |
|---|---|
| `bitset_novo(n: stone) -> Bitset` | Conjunto vazio com lugar para os numeros de 0 a `n`-1. |
| `bitset_liga(b: Bitset, i: stone) -> void` | Poe `i` no conjunto. |
| `bitset_desliga(b: Bitset, i: stone) -> void` | Tira `i` do conjunto. |
| `bitset_tem(b: Bitset, i: stone) -> bool` | `i` esta no conjunto? |
| `bitset_conta(b: Bitset) -> stone` | Quantos numeros ha no conjunto. |
| `bitset_proximo(b: Bitset, de: stone) -> stone` | Menor numero do conjunto que seja maior ou igual a `de`, ou -1. Para percorrer tudo: comece em 0 e continue de i + 1. |
| `bitset_uniao(a: Bitset, b: Bitset) -> Bitset` | Conjunto novo com o que esta em `a` ou em `b`. Os dois precisam ter o mesmo tamanho, aqui e nas duas funcoes seguintes. |
| `bitset_intersecao(a: Bitset, b: Bitset) -> Bitset` | Conjunto novo com o que esta em `a` e em `b`. |
| `bitset_diferenca(a: Bitset, b: Bitset) -> Bitset` | Conjunto novo com o que esta em `a` e nao esta em `b`. |
| `bitset_igual(a: Bitset, b: Bitset) -> bool` | Mesmo tamanho e mesmos numeros? |

Tipos:

```ofs
monolith Bitset { n: stone  palavras: Array<stone> }
```

## Limites

- O tamanho é fixo na criação.
- Para números esparsos ou muito grandes, um `Map` gasta menos memória.

## Testes

```bash
bash pacotes/bitset/tests/run.sh
```

## Dependências

Nenhum outro pacote.
