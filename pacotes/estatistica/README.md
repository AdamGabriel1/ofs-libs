# estatistica

Resumos numericos para listas de `f64` em OFS: media, variancia, desvio padrao, minimo, maximo, mediana e percentis. Util para medir performance e resumir logs. Declare as listas como `Array<crystal>`: com o nome `f64`, o `ofs build` falha.

## Uso

```
attach {F:lib/estatistica.ofs}

core main() {
    forge v: Array<crystal> = [];
    ofs_array_push(v, 2.0);
    ofs_array_push(v, 4.0);
    ofs_array_push(v, 9.0);

    forge m: EstResultado = estatistica.media(v);
    if (m.ok) { echo("media " + m.valor); }

    forge p95: EstResultado = estatistica.percentil(v, 95.0);
}
```

## API

Toda funcao devolve `EstResultado { ok: bool, valor: crystal }`. Quando `ok` e `false`, `valor` vale `0.0` e nao ha resultado (lista vazia, amostra com menos de 2 elementos para variancia amostral, ou `p` fora de 0..100).

| Funcao | Descricao |
|---|---|
| `media(v)` | Media aritmetica |
| `variancia_populacional(v)` | Soma dos desvios ao quadrado / n |
| `variancia_amostral(v)` | Soma dos desvios ao quadrado / (n - 1), exige n >= 2 |
| `desvio_populacional(v)` | Raiz da variancia populacional |
| `desvio_amostral(v)` | Raiz da variancia amostral |
| `minimo(v)` / `maximo(v)` | Menor e maior valor |
| `mediana(v)` | Equivale a `percentil(v, 50.0)` |
| `percentil(v, p)` | Percentil `p` em 0..100, interpolacao linear |

A entrada nunca e alterada. Mediana e percentis ordenam uma copia.

## Percentil

Com `n` valores ordenados, a posicao e `p / 100 * (n - 1)`. Se cair entre dois indices, o resultado e interpolado linearmente. Mesmo criterio do numpy (`method="linear"`).

## Limites

- Ordenacao por insercao, O(n^2). Adequada para listas de centenas de amostras.
- Sem tratamento de NaN.

## Testes

```
bash pacotes/estatistica/tests/run.sh
```

## Licenca

Apache-2.0. Veja `LICENSE`.
