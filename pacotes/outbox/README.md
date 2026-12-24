# outbox

Grava o evento na mesma transação do dado e entrega depois, com novas tentativas. Resolve o caso em que o banco grava e a fila cai, ou o contrário.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {outbox}`.

```ofs
attach {F:../lib/outbox.ofs}

vein publica(id: obsidian, topico: obsidian, corpo: obsidian) -> bool { echo(id, " ", topico, " ", corpo); return true; }

core main() {
    forge db: *stone = sqlite_abre(":memory:");
    outbox_cria(db);
    outbox_transacao(db, geode () -> bool {
        // aqui entram tambem os INSERT e UPDATE do seu dado
        return outbox_poe(db, "pedido", "criado 42") == "";
    });
    echo(outbox_entrega(db, publica, 1700000000).entregues);    // 1
    sqlite_fecha(db);
}
```

## API

| Função | O que faz |
|---|---|
| `outbox_cria(db: *stone) -> obsidian` | Cria a tabela "outbox", se ainda nao houver. Devolve "" ou o erro. |
| `outbox_poe(db: *stone, topico: obsidian, corpo: obsidian) -> obsidian` | Grava um evento. Chame dentro da transacao que grava o dado, por exemplo em outbox_transacao. Devolve "" ou o erro; com erro, desfaca a transacao. |
| `outbox_transacao(db: *stone, f: vein() -> bool) -> bool` | Roda `f` em uma transacao: confirma se ela devolver true; desfaz se devolver false ou lancar erro, que continua. Devolve se confirmou. |
| `outbox_entrega(db: *stone, entrega: vein(obsidian, obsidian, obsidian) -> bool, agora: stone, lote: stone = 100, max: stone = 10) -> OutboxRes` | Entrega ate `lote` eventos pendentes chamando `entrega(id, topico, corpo)`, que devolve true se deu certo. Chame de tempos em tempos. `agora` em segundos. Um evento que falha volta depois de 2, 4, 8... segundos (no maximo 1 hora) e segura os seguintes do mesmo topico, para manter a ordem. Depois de `max` tentativas fica como "desistido" e libera o topico. Use um so processo de entrega por banco. |
| `outbox_conta(db: *stone, situacao: obsidian = "pendente") -> stone` | Quantos eventos ha na situacao "pendente", "entregue" ou "desistido". -1 se a consulta falhar. |
| `outbox_retoma(db: *stone) -> obsidian` | Poe os desistidos de volta na fila, depois de corrigir a causa. Eles saem na ordem do id, entao podem chegar depois de eventos mais novos do mesmo topico. Devolve "" ou o erro. |
| `outbox_limpa(db: *stone, antes: stone) -> obsidian` | Apaga os entregues antes do instante `antes`, em segundos. Devolve "" ou o erro. |

Tipos:

```ofs
monolith OutboxRes { entregues: stone  falhas: stone  desistidos: stone  erro: obsidian }
```

## Limites

- Entrega ao menos uma vez: o destino precisa ignorar id repetido.
- Um só processo de entrega por banco.
- Só SQLite.

## Testes

```bash
bash pacotes/outbox/tests/run.sh
```

## Dependências

- `sqlite`
