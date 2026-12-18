# mqtt

Cliente MQTT 3.1.1 (OASIS) sobre TCP, para IoT. Só QoS 0, sem TLS e com clean session
sempre ligada. Dependência: `ofsweb` (socket).

- Código: `lib/mqtt_pacote.ofs` (codec puro, testável) e `lib/mqtt_cliente.ofs` (rede).
- Testes: `bash pacotes/mqtt/tests/run.sh` (broker falso em Python, sem internet).
- Estado: beta.

## Uso

```
attach {F:lib/mqtt_cliente.ofs}

forge c: MqttConexao = mqtt_conectar("127.0.0.1", 1883, "meu-cliente", 60, "", "", 10000);
if (c.ok) {
    forge carga: Array<stone> = mqtt_arr_de_texto("23.5");
    mqtt_publicar(c, "sensor/temp", carga, false);
    mqtt_assinar(c, "atuador/#");
    forge m: MqttPublicacao = mqtt_proxima(c, 5000);   // m.ok, m.topic, m.payload
    mqtt_ping(c);                                       // chame antes do keepalive
    mqtt_desconectar(c);
}
```

## API

| Função | Saída |
|---|---|
| `mqtt_conectar(host, porta, clientid, keepalive, usuario, senha, prazo_ms)` | `MqttConexao` (`ok`, `erro`, `codigo` do CONNACK) |
| `mqtt_publicar(c, topico, payload, retain)` | `bool` (payload é `Array<stone>` de bytes) |
| `mqtt_assinar(c, filtro)` | `bool` |
| `mqtt_proxima(c, espera_ms)` | `MqttPublicacao` (`ok`, `erro`, `topic`, `payload`, `retain`) |
| `mqtt_ping(c)` | `bool` |
| `mqtt_desconectar(c)` | `void` |

O codec também é público (`mqtt_connect`, `mqtt_publish`, `mqtt_subscribe`,
`mqtt_parse_connack`, `mqtt_parse_suback`, `mqtt_parse_publish`, ...) e devolve
`MqttBytes` com `ok`/`erro`.

## Erros

`erro` vem em texto. Falha de I/O, prazo com bytes já lidos, pacote inválido ou pacote
acima de 1 MiB fecham a conexão (`c.ok = false`). Em `mqtt_proxima`, sem mensagem no
prazo, `erro` é `sem_mensagem` e a conexão continua aberta. `connack_recusado` traz o
código em `c.codigo`.

## Limites

- Só QoS 0. PUBLISH recebido com QoS 1 ou 2 é recusado (`qos_nao_suportado`).
- Sem TLS: credenciais e dados vão em texto puro no socket.
- Pacote recebido até 1 MiB. Prazo de socket em segundos inteiros (granularidade de 1 s).
- Mensagens que chegam antes do SUBACK ficam numa fila de até 1024 itens.
- Sem reconexão automática e sem keepalive automático: o chamador envia `mqtt_ping`.
