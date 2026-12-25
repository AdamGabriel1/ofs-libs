# nats

Publica e recebe mensagens pelo servidor NATS, com grupos que dividem o trabalho e pedidos que esperam resposta.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque os
`attach` por `attach {nats}`.

```ofs
attach {F:../lib/nats.ofs}

core main() {
    forge c: Nats = nats_conecta("127.0.0.1");
    if (!c.aberta) { quake c.erro; }
    nats_assina(c, "pedidos.*", "trabalhadores");    // quem usa o mesmo grupo divide as mensagens
    nats_publica(c, "pedidos.novo", "pedido 42");
    forge m: NatsMsg = nats_recebe(c, 5);
    if (m.ok) { echo(m.assunto + ": " + m.corpo); nats_responde(c, m, "feito"); }
    forge r: NatsMsg = nats_pede(c, "hora.certa", "", 2);
    if (!r.ok) { echo("ninguem respondeu"); }
    nats_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `nats_assunto_ok(s: obsidian, curinga: bool = false) -> bool` | Assunto valido: partes separadas por ponto, sem espaco nem controle. Curingas (* e >) so para assinar. |
| `nats_confirma(c: Nats) -> bool` | Espera o servidor tratar tudo o que foi enviado ate aqui. Mensagens que chegarem no meio vao para a fila. |
| `nats_conecta(host: obsidian, porta: stone = 4222, usuario: obsidian = "", senha: obsidian = "", token: obsidian = "", prazo: stone = 10) -> Nats` | Conecta. Use usuario e senha, ou so `token`, ou nada, conforme o servidor. Confira c.aberta. Tudo vai sem cifra: use so em rede confiavel. |
| `nats_publica(c: Nats, assunto: obsidian, corpo: obsidian, resposta: obsidian = "") -> bool` | Publica um texto. O NATS nao confirma cada mensagem: chame nats_confirma depois da ultima se precisar saber que chegaram. false com c.aberta=true: assunto ou tamanho invalido, motivo em c.erro. |
| `nats_assina(c: Nats, assunto: obsidian, grupo: obsidian = "") -> stone` | Assina um assunto e devolve o numero da assinatura, ou 0 se falhar. "pedidos.*" casa uma parte; "pedidos.>" casa todo o resto. Assinantes com o mesmo `grupo` dividem as mensagens: cada uma vai para um so. |
| `nats_cancela(c: Nats, assinatura: stone) -> bool` | Cancela uma assinatura. |
| `nats_recebe(c: Nats, prazo: stone = 10, assinatura: stone = 0) -> NatsMsg` | Proxima mensagem; de uma assinatura so, se informada (as outras ficam na fila). Espera ate `prazo` segundos; se nada chegar, ok e false e a conexao continua aberta. |
| `nats_pede(c: Nats, assunto: obsidian, corpo: obsidian, prazo: stone = 5) -> NatsMsg` | Manda um pedido e espera uma resposta. ok=false se ninguem responder no prazo (em segundos). |
| `nats_responde(c: Nats, m: NatsMsg, corpo: obsidian) -> bool` | Responde a uma mensagem que veio de nats_pede. false se ela nao espera resposta. |
| `nats_fecha(c: Nats) -> void` | Encerra, esperando o servidor receber o que ja foi enviado. |

Tipos:

```ofs
monolith NatsMsg { ok: bool  assunto: obsidian  corpo: obsidian  resposta: obsidian  assinatura: stone }
monolith Nats { fd: stone  aberta: bool  erro: obsidian  buf: *stone  i: stone  n: stone  seq: stone  maximo: stone  fila: Array<NatsMsg> }
```

## Limites

- Entrega no máximo uma vez: sem JetStream, uma mensagem publicada sem assinante conectado se perde.
- Sem TLS: se o servidor exige, a conexão é recusada antes de a senha ser enviada. Sem isso, usuário, senha e mensagens passam abertos pela rede.
- Sem cabeçalhos, NKey, JWT nem reconexão automática.
- O servidor derruba quem passa minutos sem responder ao PING dele: chame `nats_recebe` com frequência.
- Corpos são texto: bytes 0 são descartados na leitura.
- Testado contra um servidor falso, não contra um NATS real.

## Testes

```bash
bash pacotes/nats/tests/run.sh
```

## Dependências

Nenhum outro pacote.
