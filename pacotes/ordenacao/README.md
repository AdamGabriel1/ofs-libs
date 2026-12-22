# ordenacao

Algoritmos de ordenação genéricos, no lugar, com comparador do chamador. A `sort` da stdlib cobre `stone`, `crystal` e `obsidian`; este pacote aceita qualquer tipo, inclusive `monolith`, e deixa escolher o algoritmo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ordenacao}`.

```ofs
attach {F:../lib/ordenacao.ofs}

monolith Pessoa { nome: obsidian  idade: stone }

vein pessoa(nome: obsidian, idade: stone) -> Pessoa {
    forge p: Pessoa;
    p.nome = nome; p.idade = idade;
    return p;
}

core main() {
    forge v: Array<Pessoa> = [];
    ofs_array_push(v, pessoa("Ana", 31));
    ofs_array_push(v, pessoa("Bia", 25));
    ofs_array_push(v, pessoa("Caio", 31));
    // estavel: Ana continua antes de Caio
    ord_mesclagem<Pessoa>(v, geode (a: Pessoa, b: Pessoa) -> stone { return a.idade - b.idade; });
    cycle (p in v) { echo(p.nome); }
    forge n: Array<stone> = [5, 2, 9];
    ord_rapida<stone>(n, ord_cmp_stone);
    echo(n[0]);
}
```

## API

| Função | O que faz |
|---|---|
| `ord_insercao<T>(a: Array<T>, cmp: vein(T, T) -> stone) -> void` | Insercao: O(n^2), estavel. Boa para listas curtas ou quase ordenadas. |
| `ord_insercao_faixa<T>(a: Array<T>, de: stone, ate: stone, cmp: vein(T, T) -> stone) -> void` | Insercao so na faixa [de, ate). |
| `ord_mesclagem<T>(a: Array<T>, cmp: vein(T, T) -> stone) -> void` | Mesclagem (mergesort) de baixo para cima: O(n log n) sempre, estavel, usa um array auxiliar. |
| `ord_rapida<T>(a: Array<T>, cmp: vein(T, T) -> stone) -> void` | Rapida (quicksort, tres vias, pivo mediana de tres): O(n log n) em media, com troca para heap se a profundidade passar do limite. |
| `ord_rapida_faixa<T>(a: Array<T>, de: stone, ate: stone, lim: stone, cmp: vein(T, T) -> stone) -> void` | Passo recursivo de ord_rapida na faixa [de, ate); `lim` e a profundidade que resta antes de usar heap. |
| `ord_heap<T>(a: Array<T>, cmp: vein(T, T) -> stone) -> void` | Heap (heapsort): O(n log n) sempre, sem memoria extra, nao estavel. |
| `ord_heap_faixa<T>(a: Array<T>, de: stone, ate: stone, cmp: vein(T, T) -> stone) -> void` | Heapsort so na faixa [de, ate). |
| `ord_desce<T>(a: Array<T>, base: stone, i: stone, n: stone, cmp: vein(T, T) -> stone) -> void` | Restaura a propriedade de heap a partir do no i (uso interno do heapsort). |
| `ord_ordenada<T>(a: Array<T>, cmp: vein(T, T) -> stone) -> bool` | A lista esta em ordem segundo o comparador? |
| `ord_cmp_stone(a: stone, b: stone) -> stone` | Comparador crescente de inteiros. |
| `ord_cmp_crystal(a: crystal, b: crystal) -> stone` | Comparador crescente de numeros reais. |
| `ord_cmp_texto(a: obsidian, b: obsidian) -> stone` | Comparador de texto por bytes (UTF-8: igual a ordem dos code points). |

## Notas

- Na dúvida, use `ord_mesclagem`: é estável e nunca passa de O(n log n).

## Limites

- O comparador precisa ser consistente (ordem total). Com comparador inconsistente a ordem final é indefinida, mas nenhum elemento se perde.

## Testes

```bash
bash pacotes/ordenacao/tests/run.sh
```

## Dependências

Nenhum outro pacote.
