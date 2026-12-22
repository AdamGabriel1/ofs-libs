# moeda

Valores em reais sobre o pacote `decimal`, sem ponto flutuante: formatação e leitura no padrão brasileiro, arredondamento, percentual e rateio em parcelas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {moeda}`.

```ofs
attach {F:../lib/moeda.ofs}

core main() {
    forge total: Decimal = moeda_ler("R$ 1.234,56");
    if (!total.ok) { echo(total.erro); return; }
    forge taxa: Decimal = moeda_percentual(total, decimal.ler("2.5"));
    echo(moeda_formata(taxa));                                  // R$ 30,86
    echo(moeda_formata(decimal.somar(total, taxa)));            // R$ 1.265,42
    cycle (parcela in moeda_rateia(total, 5)) { echo(moeda_formata(parcela)); }
}
```

## API

| Função | O que faz |
|---|---|
| `moeda_arredonda(d: Decimal, escala: stone, modo: obsidian) -> Decimal` | Arredonda para `escala` casas. modo "par": meio vai para o par (bancario, NBR 5891); modo "cima": meio se afasta de zero; modo "trunca": corta. |
| `moeda_formata(d: Decimal) -> obsidian` | Texto "R$ 1.234,56" ("-R$ 1.234,56" se negativo), com duas casas e arredondamento "par". Vazio se d for erro. |
| `moeda_ler(s: obsidian) -> Decimal` | Le "R$ 1.234,56", "1234,56", "-R$ 10" ou "1.000". O ponto e sempre separador de milhar e precisa estar no lugar certo. |
| `moeda_centavos(c: stone) -> Decimal` | Quantia em centavos para Decimal com duas casas. |
| `moeda_percentual(d: Decimal, pct: Decimal) -> Decimal` | pct% de d, arredondado para centavos com modo "par". Ex.: 7.5% de 200,00 = 15,00. |
| `moeda_rateia(d: Decimal, n: stone) -> Array<Decimal>` | Divide em n parcelas de centavos inteiros cuja soma e exatamente o total; as primeiras levam o centavo que sobra. Vazio se n < 1 ou d for erro. |

## Limites

- Só o formato brasileiro (`R$ 1.234,56`). Não faz câmbio.

## Testes

```bash
bash pacotes/moeda/tests/run.sh
```

## Dependências

Pacotes: `decimal`.
