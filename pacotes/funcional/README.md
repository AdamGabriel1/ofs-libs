# funcional

Funções de ordem superior para `Array<T>` de qualquer tipo: mapear, filtrar, reduzir, agrupar, combinar, além de compor funções, fixar argumentos e guardar resultados.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {funcional}`.

```ofs
attach {F:../lib/funcional.ofs}

core main() {
    forge pares: Array<stone> = fn_filtra<stone>(fn_intervalo(1, 11), geode (x: stone) -> bool { return x % 2 == 0; });
    forge quad: Array<stone> = fn_mapa<stone, stone>(pares, geode (x: stone) -> stone { return x * x; });
    echo(fn_reduz<stone, stone>(quad, 0, geode (a: stone, x: stone) -> stone { return a + x; }));   // 220
}
```

## API

| Função | O que faz |
|---|---|
| `fn_mapa<T, U>(l: Array<T>, f: vein(T) -> U) -> Array<U>` | Aplica `f` a cada item. |
| `fn_filtra<T>(l: Array<T>, f: vein(T) -> bool) -> Array<T>` | Itens em que `f` devolve true. |
| `fn_divide<T>(l: Array<T>, f: vein(T) -> bool) -> FnPartes<T>` | Separa em `sim` (f devolve true) e `nao`. |
| `fn_reduz<T, A>(l: Array<T>, ini: A, f: vein(A, T) -> A) -> A` | Acumula da esquerda para a direita, a partir de `ini`. |
| `fn_parciais<T, A>(l: Array<T>, ini: A, f: vein(A, T) -> A) -> Array<A>` | Como fn_reduz, guardando cada resultado parcial (o primeiro e `ini`). |
| `fn_mapa_junta<T, U>(l: Array<T>, f: vein(T) -> Array<U>) -> Array<U>` | Aplica `f`, que devolve uma lista, e junta tudo numa lista so. |
| `fn_combina<A, B, C>(a: Array<A>, b: Array<B>, f: vein(A, B) -> C) -> Array<C>` | Combina duas listas item a item, ate o fim da menor. |
| `fn_acha<T>(l: Array<T>, f: vein(T) -> bool) -> FnAchado<T>` | Primeiro item em que `f` devolve true. Sem nenhum: ok=false e indice -1. |
| `fn_algum<T>(l: Array<T>, f: vein(T) -> bool) -> bool` | Algum item atende? Lista vazia: false. |
| `fn_todos<T>(l: Array<T>, f: vein(T) -> bool) -> bool` | Todos atendem? Lista vazia: true. |
| `fn_conta<T>(l: Array<T>, f: vein(T) -> bool) -> stone` | Quantos atendem. |
| `fn_trecho<T>(l: Array<T>, de: stone, ate: stone) -> Array<T>` | Trecho de `de` ate antes de `ate`, ajustado aos limites da lista. |
| `fn_enquanto<T>(l: Array<T>, f: vein(T) -> bool) -> Array<T>` | Itens do comeco enquanto `f` devolver true. |
| `fn_inverte<T>(l: Array<T>) -> Array<T>` | Lista ao contrario. |
| `fn_agrupa<T>(l: Array<T>, f: vein(T) -> obsidian) -> FnGrupos<T>` | Agrupa pela chave que `f` devolve. As chaves e os itens ficam na ordem em que apareceram. |
| `fn_unicos<T>(l: Array<T>, f: vein(T) -> obsidian) -> Array<T>` | Tira repetidos pela chave que `f` devolve. Fica o primeiro de cada. |
| `fn_intervalo(de: stone, ate: stone) -> Array<stone>` | Inteiros de `de` ate antes de `ate`. |
| `fn_compoe<A, B, C>(f: vein(A) -> B, g: vein(B) -> C) -> vein(A) -> C` | Nova funcao: primeiro `f`, depois `g`. |
| `fn_parcial<A, B, C>(f: vein(A, B) -> C, a: A) -> vein(B) -> C` | Fixa o primeiro argumento de uma funcao de dois. |
| `fn_troca<A, B, C>(f: vein(A, B) -> C) -> vein(B, A) -> C` | Troca a ordem dos dois argumentos. |
| `fn_nega<T>(f: vein(T) -> bool) -> vein(T) -> bool` | Condicao contraria. |
| `fn_memo<T>(f: vein(obsidian) -> T) -> vein(obsidian) -> T` | Guarda o resultado por chave: a funcao so roda uma vez para cada texto. Sem limite de itens. |

Tipos:

```ofs
monolith FnPartes<T> { sim: Array<T>  nao: Array<T> }
monolith FnGrupos<T> { chaves: Array<obsidian>  grupos: Array<Array<T>> }
monolith FnAchado<T> { ok: bool  indice: stone  valor: T }
```

## Limites

- As listas são criadas na hora; não há avaliação preguiçosa nem listas infinitas.

## Testes

```bash
bash pacotes/funcional/tests/run.sh
```

## Dependências

Nenhum outro pacote.
