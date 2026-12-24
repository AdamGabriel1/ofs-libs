# juros

Contas de financiamento e investimento: montante, parcelas pelas tabelas Price e SAC, VPL e TIR.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {juros}`.

```ofs
attach {F:../lib/juros.ofs}

core main() {
    // R$ 1.000,00 em 3 vezes a 2% ao mes
    forge lista: Array<Parcela> = juros_price(100000, 0.02, 3);
    forge i_p: stone = 0;
    while (i_p < ofs_array_len(lista)) {
        forge p: Parcela = lista[i_p];
        i_p = i_p + 1; echo(p.numero, ": ", p.valor, " (juros ", p.juros, ", saldo ", p.saldo, ")"); }
    echo(juros_montante(100000, 0.01, 12));    // 112683
}
```

## API

| Função | O que faz |
|---|---|
| `juros_montante(capital: stone, taxa: crystal, n: stone) -> stone` | Montante de `capital` depois de `n` periodos. |
| `juros_equivalente(taxa: crystal, vezes: crystal) -> crystal` | Taxa equivalente em outro periodo. De mensal para anual: vezes = 12. De anual para mensal: vezes = 1.0 / 12.0. |
| `juros_parcela(valor: stone, taxa: crystal, n: stone) -> stone` | Valor da parcela fixa (Price) de um emprestimo em `n` vezes, com a primeira um periodo depois. |
| `juros_price(valor: stone, taxa: crystal, n: stone) -> Array<Parcela>` | Tabela Price: parcelas iguais. A ultima muda alguns centavos para o saldo fechar em zero. |
| `juros_sac(valor: stone, taxa: crystal, n: stone) -> Array<Parcela>` | Tabela SAC: amortizacao constante e parcelas que diminuem. |
| `juros_vpl(taxa: crystal, fluxos: Array<stone>) -> stone` | Valor presente liquido. `fluxos[0]` e hoje, `fluxos[1]` daqui a um periodo, e assim por diante; saida de dinheiro e negativa. |
| `juros_tir(fluxos: Array<stone>) -> Taxa` | Taxa interna de retorno: a taxa em que o valor presente e zero, entre -99% e 1000% por periodo. ok=false se nao achar troca de sinal nessa faixa. Se o fluxo troca de sinal mais de uma vez pode haver varias; devolve uma delas. |

Tipos:

```ofs
monolith Parcela { numero: stone  valor: stone  juros: stone  amortizacao: stone  saldo: stone }
monolith Taxa { ok: bool  valor: crystal }
```

## Limites

- Cada parcela é arredondada para o centavo mais próximo; contratos podem usar outra regra.
- Não inclui IOF, seguro nem tarifas, então a taxa não é o CET.
- As contas usam ponto flutuante: valores acima de 90 trilhões de reais perdem centavos.

## Testes

```bash
bash pacotes/juros/tests/run.sh
```

## Dependências

Nenhum outro pacote.
