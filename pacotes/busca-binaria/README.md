# busca-binaria

Busca binária genérica em listas ordenadas: limite inferior e superior, ocorrência exata, faixa de iguais, inserção ordenada e busca do primeiro inteiro que satisfaz um predicado.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {busca_binaria}`.

```ofs
attach {F:../lib/busca_binaria.ofs}

vein cmp(a: stone, b: stone) -> stone { return a - b; }

core main() {
    forge notas: Array<stone> = [2, 5, 5, 7, 10];
    forge r: BuscaRes = busca_exata<stone>(notas, 7, cmp);
    echo(r.achou, " ", r.pos);                         // true 3
    forge f: BuscaFaixa = busca_faixa<stone>(notas, 5, cmp);
    echo("quantos 5: ", f.fim - f.inicio);             // 2
    busca_insere<stone>(notas, 6, cmp);
    echo(notas[3]);                                    // 6
    // menor lado cujo quadrado passa de 1000
    echo(busca_primeiro(0, 1000, geode (x: stone) -> bool { return x * x > 1000; }));   // 32
}
```

## API

| Função | O que faz |
|---|---|
| `busca_inferior<T>(a: Array<T>, chave: T, cmp: vein(T, T) -> stone) -> stone` | Primeira posicao cujo elemento e >= chave (tamanho da lista se nao houver). |
| `busca_superior<T>(a: Array<T>, chave: T, cmp: vein(T, T) -> stone) -> stone` | Primeira posicao cujo elemento e > chave (tamanho da lista se nao houver). |
| `busca_exata<T>(a: Array<T>, chave: T, cmp: vein(T, T) -> stone) -> BuscaRes` | Primeira ocorrencia da chave. Se nao achar, `pos` e onde ela deveria ser inserida. |
| `busca_faixa<T>(a: Array<T>, chave: T, cmp: vein(T, T) -> stone) -> BuscaFaixa` | Faixa [inicio, fim) dos elementos iguais a chave. Vazia (inicio == fim) se nao houver. |
| `busca_insere<T>(a: Array<T>, x: T, cmp: vein(T, T) -> stone) -> stone` | Insere mantendo a ordem, depois dos iguais. Devolve a posicao usada. O(n) pelo deslocamento. |
| `busca_primeiro(lo: stone, hi: stone, pred: vein(stone) -> bool) -> stone` | Menor inteiro em [lo, hi) para o qual o predicado e verdadeiro (hi se nenhum). O predicado tem de ser monotono: falso ate certo ponto e verdadeiro dali em diante. |

Tipos:

```ofs
monolith BuscaRes { achou: bool  pos: stone }
monolith BuscaFaixa { inicio: stone  fim: stone }
```

## Limites

- A lista precisa já estar ordenada pelo mesmo comparador; a função não confere.

## Testes

```bash
bash pacotes/busca-binaria/tests/run.sh
```

## Dependências

Nenhum outro pacote.
