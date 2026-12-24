# syslog

Envia registros para um servidor syslog (rsyslog, syslog-ng, Graylog) no formato RFC 5424.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {syslog}`.

```ofs
attach {F:../lib/syslog.ofs}

core main() {
    forge s: Syslog = syslog_abre("127.0.0.1", "loja", 16);
    syslog_envia(s, 6, "servidor no ar");
    syslog_envia_dados(s, 4, "login recusado", ["usuario", "ip"], ["ana", "10.0.0.7"]);
    syslog_fecha(s);
}
```

## API

| Função | O que faz |
|---|---|
| `syslog_abre(host: obsidian, programa: obsidian, origem: stone = 1, porta: stone = 514) -> Syslog` | Abre o envio. `origem` e a facility: 1 programas de usuario, 3 servicos, 4 autenticacao, 16 a 23 locais (local0 a local7). |
| `syslog_formata(s: Syslog, gravidade: stone, mensagem: obsidian, nomes: Array<obsidian>, valores: Array<obsidian>, agora: stone) -> obsidian` | Monta a linha. `gravidade`: 0 emergencia, 1 alerta, 2 critico, 3 erro, 4 aviso, 5 notavel, 6 informacao, 7 depuracao. nomes[i] e valores[i] viram dados estruturados. `agora` em milissegundos. Controles e quebras de linha da mensagem viram espaco, para um texto de fora nao forjar outra linha no registro. |
| `syslog_envia_dados(s: Syslog, gravidade: stone, mensagem: obsidian, nomes: Array<obsidian>, valores: Array<obsidian>) -> bool` | Envia com dados estruturados. true quer dizer que saiu daqui: o UDP nao confirma a chegada. |
| `syslog_envia(s: Syslog, gravidade: stone, mensagem: obsidian) -> bool` | Envia uma mensagem. |
| `syslog_fecha(s: Syslog) -> void` | Fecha. |

Tipos:

```ofs
monolith Syslog { fd: stone  maquina: obsidian  programa: obsidian  origem: stone }
```

## Limites

- UDP não confirma a entrega nem cifra. Sem TCP, TLS ou `/dev/log`.
- Mensagens acima de 2048 bytes são cortadas.
- Os dados estruturados usam o identificador `dados@32473`.
- Só IPv4.

## Testes

```bash
bash pacotes/syslog/tests/run.sh
```

## Dependências

Nenhum outro pacote.
