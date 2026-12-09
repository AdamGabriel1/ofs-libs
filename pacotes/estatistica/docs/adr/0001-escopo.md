# ADR 0001: escopo do pacote estatistica

## Status

Aceita.

## Contexto

Logs e medicoes de performance precisam de resumos numericos simples: media, dispersao, extremos e percentis. A linguagem OFS tem tipo `f64` (alias `crystal`), aritmetica de ponto flutuante, `ofs_sqrt` e arrays `Array<f64>`. Nao ha builtin de ordenacao nem de arredondamento para baixo.

## Decisao

- Entrada: `Array<f64>`.
- Saida: `EstResultado { ok: bool, valor: f64 }`. Lista vazia ou criterio invalido devolve `ok = false`, sem excecao.
- Inclui: media, variancia e desvio padrao (populacional e amostral), minimo, maximo, mediana e percentis por interpolacao linear.
- Percentil usa posicao `p / 100 * (n - 1)`, o criterio `linear` do numpy.
- A entrada nunca e alterada: mediana e percentis ordenam uma copia.
- Ordenacao por insercao, escrita no proprio pacote, porque a linguagem nao oferece uma.

## Fora de escopo

- Desvio absoluto mediano, moda, histograma, regressao e estatistica incremental (Welford).
- Tipos inteiros especificos e genericos (a linguagem ainda nao os tem).
- Dados ausentes ou NaN: a linguagem nao tem representacao de NaN testada aqui.

## Consequencias

- Listas grandes pagam O(n^2) na ordenacao. Para uso de logs e performance, com centenas de amostras, isso e aceitavel. Se virar gargalo, a ordenacao sai para um algoritmo O(n log n) sem mudar a API.
- Variancia amostral com n < 2 nao e definida, e o pacote devolve `ok = false` em vez de inventar um valor.
