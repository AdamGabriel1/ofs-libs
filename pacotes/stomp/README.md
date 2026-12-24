# stomp

Envia e recebe mensagens de filas e tópicos por STOMP 1.2, com confirmação de entrega.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {stomp}`.

```ofs
attach {F:../lib/stomp.ofs}

core main() {
    forge c: Stomp = stomp_conecta("127.0.0.1", 61613, "guest", "guest", "/");
    if (!c.aberta) { quake c.erro; }
    stomp_envia(c, "/queue/pedidos", "pedido 42", ["persistent:true"]);
    stomp_assina(c, "/queue/pedidos");
    forge m: StompMsg = stomp_recebe(c, 5);
    if (m.ok) { echo(m.corpo); stomp_confirma(c, m); }
    stomp_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `stomp_cabecalho(m: StompMsg, nome: obsidian) -> obsidian` | Cabecalho da mensagem pelo nome; "" se nao houver. Se vier repetido, vale o primeiro. |
| `stomp_conecta(host: obsidian, porta: stone, usuario: obsidian, senha: obsidian, maquina: obsidian = "", prazo: stone = 10) -> Stomp` | Conecta e entra. `maquina` e o host virtual ("/" no RabbitMQ); "" usa o proprio host. Confira c.aberta. A senha vai sem cifra: use so em rede confiavel. |
| `stomp_envia(c: Stomp, destino: obsidian, corpo: obsidian, extras: Array<obsidian>, tipo: obsidian = "text/plain;charset=utf-8") -> bool` | Envia um texto e espera o servidor confirmar que recebeu. `destino` e algo como "/queue/pedidos" ou "/topic/avisos". `extras` sao cabecalhos "nome:valor", como "persistent:true". |
| `stomp_assina(c: Stomp, destino: obsidian, automatica: bool = false) -> obsidian` | Assina um destino e devolve o id da assinatura, ou "" se falhar. Cada mensagem precisa de stomp_confirma; as nao confirmadas voltam para a fila se a conexao cair. `automatica` dispensa a confirmacao, com risco de perda. |
| `stomp_cancela(c: Stomp, id: obsidian) -> bool` | Cancela uma assinatura. |
| `stomp_recebe(c: Stomp, prazo: stone = 10) -> StompMsg` | Proxima mensagem. Espera ate `prazo` segundos; se nada chegar, ok e false e a conexao continua aberta. |
| `stomp_confirma(c: Stomp, m: StompMsg, aceita: bool = true) -> bool` | Confirma que a mensagem foi tratada. Com `aceita` = false, devolve: o servidor manda de novo ou poe na fila de mortas, conforme a configuracao dele. |
| `stomp_fecha(c: Stomp) -> void` | Encerra, esperando o servidor receber o que ja foi enviado. |

Tipos:

```ofs
monolith StompMsg { ok: bool  comando: obsidian  destino: obsidian  corpo: obsidian  nomes: Array<obsidian>  valores: Array<obsidian> }
monolith Stomp { fd: stone  aberta: bool  erro: obsidian  buf: *stone  i: stone  n: stone  seq: stone  fila: Array<StompMsg> }
```

## Limites

- Sem TLS: usuário e senha passam abertos pela rede.
- Sem heartbeat: uma conexão parada pode ser derrubada por um firewall sem aviso.
- Sem transações STOMP.
- Corpos são texto: bytes 0 são descartados na leitura.
- Cada envio espera o recibo do servidor, então a vazão depende da latência.
- Testado contra um servidor falso, não contra ActiveMQ ou RabbitMQ reais.

## Testes

```bash
bash pacotes/stomp/tests/run.sh
```

## Dependências

Nenhum outro pacote.
