# websocket

Servidor e cliente WebSocket (RFC 6455) em OFS, em loopback (127.0.0.1). Desenho em `docs/adr/0001-desenho-websocket.md`.

## Uso

```ofs
attach {F:lib/ws_server.ofs}

vein eco(fd: stone, opcode: stone, payload: *stone, len: stone) -> void {
    ws_send_frame(fd, opcode, payload, len, 0, 0);
}

core main() {
    ws_serve("127.0.0.1", 9001, 8, eco);
}
```

```ofs
attach {F:lib/ws_client.ofs}

core main() {
    forge fd: stone = ws_connect("127.0.0.1", 9001, "/");
    ws_client_send(fd, 1, msg, 5);      // msg: *stone com 5 bytes
    ws_client_close(fd);
}
```

## API

Base64, SHA-1 e helpers de bytes (`cod_*`) vêm do pacote `codificacao` (`attach {codificacao}`), não deste pacote.

| Arquivo | Funcao | Descricao |
|---|---|---|
| `ws_aceite.ofs` | `ws_accept_key(key)` | Sec-WebSocket-Accept (`cod_sha1` + `cod_b64_encode` do GUID da RFC) |
| `ws_frame.ofs` | `ws_frame_encode`, `ws_frame_read`, `ws_frame_read_ate`, `ws_send_frame`, `ws_send_raw_bytes`, `ws_send_texto`, `ws_recv_exact`, `ws_recv_ate`, `ws_max_len` | frames; `WsFrame` com `fin`, `rsv`, `opcode`, `masked`, `len`, `payload`, `status` |
| `ws_server.ofs` | `ws_serve(host, port, backlog, cb)`, `ws_serve_conn(con, cb)`, `ws_handshake`, `ws_handshake_ate`, `ws_chave_valida` | servidor sequencial; `cb(fd, opcode, payload, len)` recebe texto e binario |
| `ws_client.ofs` | `ws_connect(host, port, path)`, `ws_connect_ate`, `ws_abre_tcp`, `ws_path_valido`, `ws_client_send`, `ws_client_close` | cliente; frames sempre mascarados; `path` deve comecar com `/` e nao ter bytes <= 32 (senao `-1`, sem abrir TCP) |

`ws_frame_read` devolve `status`:

- `0`: quadro lido completo.
- `1`: comprimento acima do limite (`cap` ou 1 MiB); payload nao lido. O servidor responde 1009, ou 1002 se o quadro tambem for invalido.
- `2`: bit alto do comprimento de 64 bits ligado. Erro de protocolo: 1002.
- `-1`: erro de socket, fim de conexao, timeout ou prazo vencido.

Comprimento de 127 bytes: o cabecalho e `0x7E 0x00 0x7F` (marcador 126 e comprimento de 16 bits). Esse caso e coberto por teste, seguido de um frame de 5 bytes, porque o marcador 126 nao pode ser confundido com o marcador 127 de 64 bits.

O servidor usa `ofsweb.parse` e `ofsweb.header` (pacote `ofsweb`, via `attach {ofsweb}`; instalado pelo Quarry como dependência). Os modulos de socket vem de `ofsweb_sock.ofs`.

## Prazos e timeouts

- Servidor: handshake com prazo total de 30 s; cada quadro (cabecalho + payload) com prazo total de 60 s. O prazo e absoluto (`sock.mono_ms`), entao um cliente que envia um byte por vez nao prende o servidor. Cada recv usa o tempo restante; `SO_RCVTIMEO` tem granularidade de 1 s.
- Cliente: `ws_abre_tcp` fixa `SO_RCVTIMEO` e `SO_SNDTIMEO` em 10 s; o handshake de `ws_connect` tem prazo de 30 s (`ws_connect_ate` aceita prazo explicito).
- Conexao ociosa ou parada e derrubada no prazo acima, sem enviar close.

## SIGPIPE

Os envios desta biblioteca usam `MSG_NOSIGNAL` (0x4000 no Linux) em `ws_send_raw_bytes` e `ws_send_texto`, inclusive no handshake. Envio a conexao fechada devolve -1, sem matar o processo.

Limitacao: o `sock.send_all` do ofsweb (pacote `ofsweb`) nao usa `MSG_NOSIGNAL`. Esta biblioteca nao o usa, mas qualquer codigo que chame `send_all` no mesmo processo ainda pode receber SIGPIPE. Nao editamos o ofsweb: a correcao fica do lado de quem chama.

## Validacao da chave

`Sec-WebSocket-Key` precisa ter 24 caracteres e decodificar em exatamente 16 bytes (Base64 da RFC 4648). Chave invalida recebe 400, sem 101.

## Limites

- Sem fragmentacao: frames com FIN=0 recebem close 1002.
- `ws_frame_read` nao rejeita quadro sem mascara (`masked == 0`): ele so informa o bit. O servidor responde 1002 nesse caso; o cliente (`ws_client.ofs`) nao verifica. Quem le frames do servidor em cliente proprio deve checar `masked == 0` e tratar como erro de protocolo (RFC 6455 5.1).
- Close com payload de 1 byte recebe 1002 (codigo incompleto, RFC 6455 5.5.1).
- Sem validacao de UTF-8 em frames de texto.
- Sem TLS (apenas ws://).
- Servidor sequencial: uma conexao por vez. Conexao parada cai no prazo (ver acima).
- Payload maximo de 1 MiB por frame (acima disso, close 1009; comprimento com bit alto, close 1002).
- Cabecalho do handshake de ate 8192 bytes (acima disso, 400).
- Sem extensoes nem subprotocolos.

## Testes

```sh
bash tests/run.sh
```

Executar a partir do diretorio do projeto ou de qualquer lugar (o script resolve o proprio diretorio). Requer `ofs` no PATH (o `run.sh` nao carrega `~/.local/bin`).

Arquivos `tests/test_*.ofs` (cada um com um numero minimo de checagens `PASS` definido em `tests/run.sh`):

| Arquivo | Cobre |
|---|---|
| `test_ws_frame.ofs` | codificacao, leitura de 5/126/127/65536 bytes, FIN, RSV, status 1 e 2, comprimento 0x80000000 (status 1) |
| `test_ws_handshake.ofs` | accept da RFC 6455; validacao do path do cliente (`ws_path_valido`) |
| `test_ws_server.ofs` | handshake 101/400, chave invalida, cabecalho de 8192 bytes, close 1002/1009, ping 126 bytes, close sem codigo, close de 1 byte (1002) |
| `test_ws_loopback.ofs` | cliente contra `servidor_eco.ofs` (texto, 126 e 65536 bytes, ping) |
| `test_ws_envio.ofs` | envio a conexao fechada sem SIGPIPE (quadros e texto) |
| `test_ws_prazo.ofs` | prazos de recv, quadro e handshake; timeout de 10 s do cliente; fim do cabecalho |

Regras do `run.sh`: cada arquivo precisa de exit 0, nenhuma linha `FAIL` e do numero minimo de `PASS`. O servidor de eco sobe em 127.0.0.1:19301 so se a porta estiver livre antes, e so e aceito se o PID estiver vivo e a porta responder.

Portas fixas em 127.0.0.1 (risco conhecido): 19101; 19201-19215; 19301; 19399; 19401-19406; 19501-19502. Se outro processo ocupar uma delas, o teste que a usa falha (o `listen` retorna -1), e o `run.sh` reporta FAIL. Nao ha fallback para porta livre, porque os programas OFS de teste usam portas constantes no codigo.

O teste de porta fechada (`ws_connect` em 19399) e o de cliente silencioso (19404) sao rapidos: o cliente silencioso corta em cerca de 2 s pelo prazo de teste, nao pelos 30 s de producao.
