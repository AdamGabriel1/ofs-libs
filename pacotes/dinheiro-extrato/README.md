# dinheiro-extrato

Compara o extrato do banco com o que era esperado e diz o que foi pago, o que está em aberto e o que ninguém reconhece.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {dinheiro_extrato}`.

```ofs
attach {F:../lib/dinheiro_extrato.ofs}

core main() {
    // em um programa, o texto vem do arquivo .ofx do banco
    forge x: OfxRes = ofx_ler("OFXHEADER:100\n\n<OFX><BANKMSGSRSV1><STMTTRNRS><STMTRS><BANKTRANLIST><STMTTRN><TRNTYPE>CREDIT<DTPOSTED>20240305<TRNAMT>150.00<FITID>1<MEMO>PIX PEDIDO0042</STMTTRN></BANKTRANLIST></STMTRS></STMTTRNRS></BANKMSGSRSV1></OFX>");
    forge conta: OfxConta = x.contas[0];
    forge esperados: Array<ExtEsperado> = [ext_esperado("pedido 42", 15000, "2024-03-04", "PEDIDO0042"), ext_esperado("pedido 43", 9900, "2024-03-05")];
    forge r: ExtRes = ext_concilia(conta.lancamentos, esperados);
    forge i_p: stone = 0;
    while (i_p < ofs_array_len(r.pares)) {
        forge p: ExtPar = r.pares[i_p];
        i_p = i_p + 1; echo(esperados[p.esperado].id, " pago (", p.motivo, ")"); }    // pedido 42 pago (documento)
    cycle (i in r.sem_lancamento) { echo(esperados[i].id, " em aberto"); }                // pedido 43 em aberto
}
```

## API

| Função | O que faz |
|---|---|
| `ext_esperado(id: obsidian, centavos: stone, data: obsidian, documento: obsidian = "") -> ExtEsperado` | Monta um item esperado. |
| `ext_concilia(lancamentos: Array<OfxLanc>, esperados: Array<ExtEsperado>, dias: stone = 3) -> ExtRes` | Concilia. `dias` e a diferenca de data aceita quando o documento nao ajuda. Um par por documento exige tambem o mesmo valor. `duvidas` tem os lancamentos com mais de um candidato (ou que disputam o mesmo): eles tambem estao em `sem_esperado`, para uma pessoa decidir. |

Tipos:

```ofs
monolith ExtEsperado { id: obsidian  centavos: stone  data: obsidian  documento: obsidian }
monolith ExtPar { lancamento: stone  esperado: stone  motivo: obsidian }
monolith ExtRes { pares: Array<ExtPar>  sem_esperado: Array<stone>  sem_lancamento: Array<stone>  duvidas: Array<stone> }
```

## Limites

- Não casa um pagamento com vários títulos, nem pagamentos parciais.
- Na dúvida entre dois candidatos, não escolhe: devolve em `duvidas`.
- Compara todos com todos: para mais de alguns milhares de lançamentos, separe por mês.

## Testes

```bash
bash pacotes/dinheiro-extrato/tests/run.sh
```

## Dependências

- `ofx`
