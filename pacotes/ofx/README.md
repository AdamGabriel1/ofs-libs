# ofx

Leitor de extratos OFX, nas versões 1.x (SGML, com tags sem fechamento) e 2.x (XML). Devolve contas, saldo contábil e lançamentos com o valor em centavos inteiros. Texto em Windows-1252 é convertido para UTF-8.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ofx}`.

```ofs
attach {F:../lib/ofx.ofs}

attach {fs}

core main() {
    fs.write("/tmp/ofs-exemplo.ofx", "OFXHEADER:100\n\n<OFX><STMTRS><CURDEF>BRL<BANKID>001<ACCTID>123\n<STMTTRN><TRNTYPE>DEBIT<DTPOSTED>20260105<TRNAMT>-45.90<FITID>1<MEMO>Mercado</STMTTRN></STMTRS></OFX>");
    forge r: OfxRes = ofx_ler(fs.read("/tmp/ofs-exemplo.ofx"));
    fs.remove("/tmp/ofs-exemplo.ofx");
    if (!r.ok) { echo(r.erro); return; }
    cycle (c in r.contas) {
        echo("conta " + c.conta);
        cycle (l in c.lancamentos) { echo(l.data + " " + l.centavos + " " + l.memo); }
    }
}
```

## API

| Função | O que faz |
|---|---|
| `ofx_utf8(s: obsidian) -> obsidian` | Converte texto Windows-1252 para UTF-8. Texto que ja e UTF-8 valido volta igual. O `ofx_ler` ja faz isso. |
| `ofx_valor(s: obsidian) -> OfxValor` | Le um valor OFX ("-1234.56", "10,5", "+3") em centavos. ok=false com outro formato ou mais de duas casas significativas. |
| `ofx_data(s: obsidian) -> obsidian` | Data OFX ("20260131", "20260131120000[-3:BRT]") como "2026-01-31". Vazio se nao comecar com 8 digitos de data. |
| `ofx_ler(texto: obsidian) -> OfxRes` | Le o extrato inteiro. ok=false (com erro) se nao houver <OFX>, nenhuma conta, ou se um valor ou data de lancamento for invalido. |
| `ofx_total(c: OfxConta) -> stone` | Soma dos lancamentos da conta, em centavos. |

Tipos:

```ofs
monolith OfxLanc { tipo: obsidian  data: obsidian  centavos: stone  id: obsidian  nome: obsidian  memo: obsidian  documento: obsidian }
monolith OfxConta { banco: obsidian  agencia: obsidian  conta: obsidian  tipo: obsidian  moeda: obsidian  tem_saldo: bool  saldo: stone  saldo_data: obsidian  lancamentos: Array<OfxLanc> }
monolith OfxRes { ok: bool  erro: obsidian  contas: Array<OfxConta> }
monolith OfxValor { ok: bool  centavos: stone }
```

## Limites

- Só leitura. Investimentos (`INVSTMTRS`) são ignorados.
- Valores com mais de duas casas significativas são recusados, não arredondados.

## Testes

```bash
bash pacotes/ofx/tests/run.sh
```

## Dependências

Nenhum outro pacote.
