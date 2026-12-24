# rateio

Divide um valor em centavos em proporção a pesos e garante que a soma das partes seja o total. Serve para frete, desconto e comissão.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {rateio}`.

```ofs
attach {F:../lib/rateio.ofs}

core main() {
    // frete de R$ 50,00 dividido pelo peso dos pacotes, em gramas
    forge r: Rateio = rateio_pesos(5000, [300, 300, 100]);
    cycle (x in r.partes) { echo(x); }    // 2143, 2143 e 714: soma 5000
}
```

## API

| Função | O que faz |
|---|---|
| `rateio_pesos(total: stone, pesos: Array<stone>) -> Rateio` | Divide `total` em proporcao a `pesos` (zero ou mais; ao menos um positivo). A soma das partes e sempre `total`, que pode ser negativo (estorno). Quem tem peso 0 recebe 0. |
| `rateio_igual(total: stone, n: stone) -> Rateio` | Divide em `n` partes iguais; as primeiras ficam com a unidade a mais. |

Tipos:

```ofs
monolith Rateio { ok: bool  erro: obsidian  partes: Array<stone> }
```

## Limites

- Trabalha com inteiros. Para partes iguais de um `Decimal`, o pacote `moeda` tem `moeda_rateia`.

## Testes

```bash
bash pacotes/rateio/tests/run.sh
```

## Dependências

Nenhum outro pacote.
