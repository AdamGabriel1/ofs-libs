# partidas-dobradas

Um razão contábil pequeno em que todo lançamento precisa fechar. Dá saldo por conta, por grupo e por data.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {partidas_dobradas}`.

```ofs
attach {F:../lib/partidas_dobradas.ofs}

core main() {
    forge r: Razao = pd_novo();
    pd_conta(r, "1.1", "Caixa", true);
    pd_conta(r, "3.1", "Vendas", false);
    echo(pd_lanca(r, "2024-05-02", "Venda à vista", [pd_debito("1.1", 5000), pd_credito("3.1", 5000)]) == "");    // true
    echo(pd_lanca(r, "2024-05-02", "Errado", [pd_debito("1.1", 5000), pd_credito("3.1", 4000)]));                 // nao fecha: ...
    echo(pd_saldo(r, "1.1"));                                                                                     // 5000
}
```

## API

| Função | O que faz |
|---|---|
| `pd_novo() -> Razao` | Razao vazio. |
| `pd_conta(r: Razao, codigo: obsidian, nome: obsidian, devedora: bool) -> bool` | Cria uma conta. `devedora` vale true para ativo e despesa e false para passivo, patrimonio e receita. false se o codigo for vazio ou ja existir. |
| `pd_debito(conta: obsidian, centavos: stone) -> Partida` | Partida a debito. |
| `pd_credito(conta: obsidian, centavos: stone) -> Partida` | Partida a credito. |
| `pd_lanca(r: Razao, data: obsidian, historico: obsidian, partidas: Array<Partida>) -> obsidian` | Grava um lancamento. Devolve "" se deu certo; se nao, o motivo, e nada e gravado. `data` em AAAA-MM-DD. Recusa soma diferente de zero, conta que nao existe e conta que tem subcontas. |
| `pd_estorna(r: Razao, i: stone, data: obsidian) -> obsidian` | Grava o contrario do lancamento `i` (contabilidade nao apaga). Devolve "" ou o motivo da recusa. |
| `pd_saldo(r: Razao, conta: obsidian, ate: obsidian = "") -> stone` | Saldo da conta e das subcontas ate o dia `ate`, inclusive ("" = tudo). Positivo quando esta do lado natural da conta. Conta inexistente e erro de programa. |
| `pd_balancete(r: Razao, ate: obsidian = "") -> Array<obsidian>` | Balancete: uma linha "codigo nome saldo" por conta, na ordem em que foram criadas, com o saldo em centavos. |

Tipos:

```ofs
monolith Conta { codigo: obsidian  nome: obsidian  devedora: bool }
monolith Partida { conta: obsidian  centavos: stone }
monolith Lancamento { data: obsidian  historico: obsidian  partidas: Array<Partida> }
monolith Razao { contas: Map<obsidian, stone>  plano: Array<Conta>  lancamentos: Array<Lancamento> }
```

## Limites

- Fica em memória: para guardar, grave os lançamentos em um banco.
- O saldo percorre todos os lançamentos a cada consulta.
- Uma moeda só.

## Testes

```bash
bash pacotes/partidas-dobradas/tests/run.sh
```

## Dependências

Nenhum outro pacote.
