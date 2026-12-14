# vetores

Operações sobre listas de `crystal` (f64) em OFS: produto escalar, norma, similaridade cosseno e top-k por similaridade. Só matemática, sem embeddings.

**Fora do registro.** Este pacote não está em `registry.json`, não tem release publicado e não foi commitado.

**Não medido:** a precisão de f64 nas operações e o desempenho no interpretador não foram medidos. Não há números de tempo nem de erro numérico neste README.

## Uso

```
attach {F:lib/vetores.ofs}

core main() {
    forge a: Array<crystal> = [3.0, 4.0];
    forge n: VetResultado = vetores.norma(a);        // ok true, valor 5.0

    forge s: Array<crystal> = [0.2, 0.9, 0.5];
    forge t: VetTopK = vetores.top_k(s, 2);          // indices [1, 2]
}
```

## API

Funções que calculam um valor devolvem `VetResultado { ok: bool, valor: crystal }`. Quando `ok` é `false`, `valor` vale `0.0`.

| Função | Descrição |
|---|---|
| `produto_escalar(a, b)` | Soma de `a[i] * b[i]`. Erro se tamanhos diferem ou lista vazia |
| `norma(a)` | Raiz da soma dos quadrados (norma euclidiana). Erro se vazia |
| `cosseno(a, b)` | `a·b / (|a| |b|)`, limitado a [-1, 1]. Erro se tamanhos diferem, lista vazia ou norma zero |

`top_k(scores, k)` devolve `VetTopK { ok: bool, indices: Array<stone> }`: os índices dos `k` maiores valores, do maior para o menor. Empate vai para o menor índice. Quando `ok` é `false`, `indices` está vazio.

Entradas com NaN ou infinito são erro em todas as funções.

A entrada nunca é alterada.

## Erros

| Caso | Resultado |
|---|---|
| Tamanhos diferentes | `ok` false |
| Lista vazia | `ok` false |
| Norma zero no cosseno | `ok` false (não devolve NaN) |
| NaN ou infinito na entrada | `ok` false |
| `k` menor que 1 ou maior que o tamanho da lista | `ok` false |

## Limites

- `top_k` usa seleção parcial, O(n * k). Adequado para `k` pequeno.
- `top_k` recebe uma lista de scores. Para calcular a similaridade de vários candidatos, chame `cosseno` para cada um e monte a lista de scores.
- Sem vetorização. Sem overflow ou underflow tratados: uma soma de quadrados fora da faixa de f64 pode virar infinito, ou um vetor muito pequeno pode dar norma zero.

## Dependências

Nenhuma. `estatistica` foi avaliado e não foi reutilizado: não há média ou variância neste pacote. Usa `ofs_sqrt`, como `estatistica`.

## Testes

```
bash pacotes/vetores/tests/run.sh
```

## Licença

Apache-2.0.
