# ADR 0001: Desenho do websocket em OFS (RFC 6455, servidor e cliente)

Status: aceita (T02 desenho; T03 implementacao e testes, com as correcoes da segunda tentativa registradas em README.md).

## Contexto

Precisamos de uma biblioteca OFS que implemente o lado servidor e o lado cliente do WebSocket (RFC 6455) em texto/binario simples, em loopback (127.0.0.1) como primeiro alvo.

Fatos verificados na analise T01 (conferidos nesta etapa contra os arquivos reais, todas as linhas citadas batem):

- A stdlib OFS nao tem SHA-1 nem Base64. `sha256.ofs` (`Obsidian-Fault-Script/ofs/dist/stdlib/sha256.ofs`) serve de esqueleto: `_gb`/`_pb` (linhas 29-47) leem e escrevem bytes por `*u8`, `_rotr` (66-68), `final()` com padding (165-194). Em `stone` (64 bits) toda soma e rotacao de 32 bits precisa de `& 4294967295`.
- Sockets em `ofsweb/lib/ofsweb_sock.ofs`: `tcp_listen(host, port, backlog)` (50), `tcp_accept` (80), `recv_into(fd, buf, off, cap)` (91), `send_all(fd, obsidian)` (99), `set_recv_timeout(fd, secs)` (23). `send_all` usa `ofs_str_len`, por isso nao serve a binario.
- Em `Obsidian-Fault-Script/ofs/dist/stdlib/net.ofs`: `tcp_send_bytes(fd, buf, len)` (132), `tcp_connect_host(host, port)` (141), `tcp_recv(fd, max_len)` (189, devolve obsidian truncado em NUL: nao usar para frames).
- `ofsweb` nao permite resposta 101 nem assumir o socket: o handler recebe so `Request`, `head_block` sempre emite `Content-Length` e `X-Frame-Options`, e `reason` nao tem 101. O servidor WebSocket precisa de um laco de accept proprio.
- `ofsweb.parse(raw: obsidian) -> Request` (linha 788) e `ofsweb.header(req, name) -> obsidian` (858) existem e podem ser reusados.
- `ofs_alloc` nao zera memoria. Put/get de bytes sao feitos com `fracture` e ponteiro `*u8`.
- Padrao de modulo do projeto: `lib/pcombinator.ofs` com `attach {F:lib/...}` no uso.

Repositorio: a pasta `ofs-fase4/websocket/` nao existia antes desta etapa. Foi criada apenas com `docs/adr/` para este ADR. Nao existe `websocket/` ainda em nenhum outro lugar do workspace (busca em profundidade 3).

## Decisoes

### 1. Estrutura de modulos

Corte proposto (um pouco diferente do T01: acrescentamos `ws_bytes.ofs` para nao duplicar `_gb`/`_pb` entre SHA-1 e frames):

| Arquivo | Responsabilidade |
|---|---|
| `lib/ws_bytes.ofs` | leitura/escrita de bytes em buffer `*stone` via `*u8`, zerar buffer, big-endian de 16 e 64 bits |
| `lib/ws_sha1.ofs` | SHA-1 sobre buffer binario (saida 20 bytes) |
| `lib/ws_base64.ofs` | Base64 padrao com padding, codificacao apenas |
| `lib/ws_frame.ofs` | codificar e decodificar frames: FIN, opcode, mascara, comprimentos 7/16/64 bits, limite de tamanho |
| `lib/ws_server.ofs` | laco de accept proprio, handshake (via ofsweb), resposta 101 escrita a mao, laco de frames |
| `lib/ws_client.ofs` | conexao em `tcp_connect_host`, handshake do cliente, envio de frames mascarados |

Dependencias: `ws_sha1` e `ws_base64` dependem so de `ws_bytes`. `ws_frame` depende de `ws_bytes`. `ws_server` e `ws_client` dependem de `ws_frame`, `ws_base64`, `ws_sha1` e de `ofsweb_sock`/`net` para socket.

### 2. Dependencia do ofsweb

Decisao: o servidor depende de `ofsweb` apenas para `parse` e `header`. Nao copiamos o parser.

Justificativa: o parser do ofsweb ja traz limites de cabecalho e de corpo, tratamento de NUL e de Content-Length, e duplicar isso e uma fonte de bug de seguranca. O custo e acoplamento a um pacote irmao via `attach`. Aceitamos esse custo. Nao usamos `ofsweb_sock` para `send` de binario (ver item 5 de alternativas), mas usamos `tcp_listen`, `tcp_accept`, `recv_into` e `set_recv_timeout`.

Ressalva: `ofsweb.parse` trabalha com obsidian (NUL-terminado). Isso e aceitavel para o handshake, porque os cabecalhos HTTP nao contem NUL. Os frames nunca passam por obsidian.

### 3. Escopo do protocolo (minimo viavel)

Incluido na v1:

- Handshake: metodo GET, `Upgrade: websocket` (sem diferenciar maiusculas), `Connection` contendo `Upgrade`, `Sec-WebSocket-Version: 13`, `Sec-WebSocket-Key` presente. Ausencia de `Sec-WebSocket-Key` gera 400. Resposta 101 com `Sec-WebSocket-Accept` = Base64(SHA-1(key + GUID)), GUID `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`.
- Frames com FIN=1 apenas. RSV1-3 devem ser 0, senao close 1002.
- Opcodes aceitos: texto (0x1) e binario (0x2), tratados como bytes opacos; ping (0x9) respondido com pong (0xA) de mesmo payload; pong (0xA) ignorado; close (0x8) respondido com close de mesmo codigo (ou vazio) e fechamento do socket.
- Comprimento 7 bits, 16 bits e 64 bits (big-endian). Limite de payload de 1 MiB (1048576 bytes). Acima disso: close 1009.
- Cliente envia sempre frames mascarados. Servidor rejeita frame nao mascarado com close 1002 (RFC exige).
- Servidor envia frames sem mascara.
- Close com codigo 1000 quando o encerramento e normal.
- Prazo total por operacao (medido com `sock.mono_ms`, CLOCK_MONOTONIC): handshake 30 s, quadro (cabecalho + payload) 60 s. Cada recv usa o tempo restante, entao um cliente que envia 1 byte por vez nao prende o servidor. O SO_RCVTIMEO (`sock.set_recv_timeout`) tem granularidade de 1 s e so limita cada recv isolado.

Fica fora da v1 (lista explicita):

- Mensagens fragmentadas (opcode 0, continuation, FIN=0): rejeitadas com close 1002. Isso e desvio da RFC, que exige suporte.
- Validacao de UTF-8 em frames de texto (RFC exige close 1007 para texto invalido). Desvio aceito.
- Extensoes (permessage-deflate etc.) e subprotocolos (`Sec-WebSocket-Protocol`).
- TLS (wss://). Somente ws:// em loopback.
- Ping iniciado pelo servidor e controle de keepalive.
- Mensagens maiores que 1 MiB (sem streaming).
- Cabecalho `Origin` (sem politica de origem).
- Decodificacao Base64 geral. Existe apenas `ws_b64_decode`, usado para validar que `Sec-WebSocket-Key` decodifica em 16 bytes.

### 4. Concorrencia

Decisao: servidor sequencial. `ws_serve` atende uma conexao por vez: aceita, faz handshake, processa frames ate close ou erro, fecha, e so entao aceita a proxima.

Limitacao explicita: enquanto uma conexao esta ativa, nenhuma outra e atendida (inclusive as que ficam na fila do `backlog`). Com os prazos da secao 3 a conexao ociosa e derrubada (30 s no handshake, 60 s por quadro), mas o servidor continua nao concorrente.

Nao prometemos multiconexao. Multiconexao exigiria `plume`/`conduit` (ou outro mecanismo de concorrencia do OFS) e fica para ADR futura, quando esses pacotes forem avaliados.

### 5. Validacao com vetores

- SHA-1("abc") = `a9993e36 4706816a ba3e2571 7850c26c 9cd0d89d`.
- SHA-1("") = `da39a3ee 5e6b4b0d 3255bfef 95601890 afd80709` (vetor adicional).
- RFC 6455, secao 1.3: Sec-WebSocket-Key `dGhlIHNhbXBsZSBub25jZQ==` gera Accept `s3pPLMBiTxaQ9kYGzzhZRbK+xOo=`.
- Base64 (RFC 4648): "" -> "", "f" -> "Zg==", "fo" -> "Zm8=", "foo" -> "Zm9v", "foobar" -> "Zm9vYmFy".

### 6. Plano de testes

- Unitarios: vetores SHA-1 e Base64 acima. Vetores de entrada com 55, 56, 63 e 64 bytes para cobrir os limites de padding do SHA-1 (ponto de risco do `final()`).
- Frames: texto curto (5 bytes), payload de 126 bytes (forca comprimento de 16 bits), payload de 65536 bytes (forca 64 bits), mascara aplicada e removida, frame com bit de mascara ausente no servidor (espera close 1002), ping/pong, close com e sem codigo, FIN=0 (espera 1002), payload acima de 1 MiB (espera 1009).
- Handshake: requisicao valida (espera 101 e Accept correto), requisicao sem `Sec-WebSocket-Key` (espera 400), versao diferente de 13 (espera 400).
- Integracao em loopback 127.0.0.1: cliente e servidor na mesma maquina, porta fixa de teste, eco de texto curto, de 126 bytes e de 65536 bytes.

## Contratos publicos (assinaturas do codigo, T03)

Convencao: buffers de bytes sao `*stone` (como `tcp_send_bytes` em net.ofs), e acesso a byte e feito via `*u8` dentro de `fracture`. Texto de entrada e saida de handshake e `obsidian`. Este bloco reflete o codigo real; a versao T02 usava nomes que nao existem (`ws_send`, `ws_frame_read(fd, buf, cap)` sem `WsFrame.rsv`/`status`).

`lib/ws_bytes.ofs`
```ofs
vein ws_get8(base: *stone, i: stone) -> stone
vein ws_put8(base: *stone, i: stone, v: stone) -> void
vein ws_zero(base: *stone, n: stone) -> void
vein ws_get16be(base: *stone, i: stone) -> stone
vein ws_put16be(base: *stone, i: stone, v: stone) -> void
vein ws_get32be(base: *stone, i: stone) -> stone
vein ws_put32be(base: *stone, i: stone, v: stone) -> void
vein ws_put64be(base: *stone, i: stone, v: stone) -> void
```

`lib/ws_sha1.ofs`
```ofs
vein ws_sha1(data: *stone, len: stone, out: *stone) -> void   // out recebe 20 bytes
vein ws_sha1_hex(data: obsidian) -> obsidian                   // apenas para testes
vein ws_accept_key(key: obsidian) -> obsidian                  // Sec-WebSocket-Accept
```

`lib/ws_base64.ofs`
```ofs
vein ws_b64_encode(data: *stone, len: stone) -> obsidian
vein ws_b64_decode(s: obsidian, out: *stone) -> stone          // bytes decodificados, ou -1 se invalido
```

`lib/ws_frame.ofs`
```ofs
monolith WsFrame {
    fin:     stone
    rsv:     stone     // bits RSV1..3 (valor 0..7)
    opcode:  stone
    masked:  stone
    len:     stone
    payload: *stone
    status:  stone     // ver abaixo
    }

vein ws_frame_encode(opcode: stone, payload: *stone, len: stone, masked: stone, key: stone, out: *stone) -> stone
    // devolve o total de bytes escritos; out precisa de len + 14 bytes
vein ws_send_frame(fd: stone, opcode: stone, payload: *stone, len: stone, masked: stone, key: stone) -> stone
    // codifica e envia um frame; 0 = ok, -1 = erro (inclui conexao fechada, sem SIGPIPE)
vein ws_send_raw_bytes(fd: stone, buf: *stone, n: stone) -> stone
    // envio com MSG_NOSIGNAL; 0 = ok, -1 = erro
vein ws_send_texto(fd: stone, s: obsidian) -> stone
    // texto (handshake) com MSG_NOSIGNAL; 0 = ok, -1 = erro
vein ws_recv_ate(fd: stone, buf: *stone, n: stone, prazo: stone) -> stone
    // le exatamente n bytes ate o instante prazo (sock.mono_ms); 0 = ok, -1 = erro/timeout/prazo
vein ws_recv_exact(fd: stone, buf: *stone, n: stone) -> stone
    // como ws_recv_ate, com prazo de quadro (60 s)
vein ws_frame_read(fd: stone, dst: *stone, cap: stone) -> WsFrame
    // prazo de quadro (60 s no total); payload desmascarado em dst (capacidade cap)
vein ws_frame_read_ate(fd: stone, dst: *stone, cap: stone, prazo: stone) -> WsFrame
    // como ws_frame_read, com prazo explicito
vein ws_max_len() -> stone                                      // 1048576
vein ws_prazo_handshake_ms() -> stone                           // 30000
vein ws_prazo_quadro_ms() -> stone                              // 60000
```

Valores de `WsFrame.status`:

- `0`: quadro lido completo.
- `1`: comprimento acima de `cap` ou de 1 MiB. Payload nao lido. O servidor responde 1009 (ou 1002 se o quadro tambem for invalido, ver `ws_serve_conn`).
- `2`: bit alto do comprimento de 64 bits ligado (negativo). Erro de protocolo: o servidor responde 1002.
- `-1`: erro de socket, fim de conexao, timeout de recv ou prazo vencido.

`lib/ws_server.ofs`
```ofs
vein ws_serve(host: obsidian, port: stone, backlog: stone, cb: vein(stone, stone, *stone, stone) -> void) -> stone
    // atende uma conexao por vez; cb(fd, opcode, payload, len) recebe texto (1) e binario (2)
    // devolve -1 se nao conseguir escutar
vein ws_serve_conn(con: stone, cb: vein(stone, stone, *stone, stone) -> void) -> void
    // handshake + laco de frames; fecha o fd ao final
vein ws_handshake(con: stone) -> stone                          // prazo de 30 s
vein ws_handshake_ate(con: stone, prazo: stone) -> stone        // 0 = 101 enviado; -1 = 400 ou erro
vein ws_chave_valida(key: obsidian) -> bool                     // 24 caracteres que decodificam em 16 bytes
vein ws_has_fim(buf: *stone, n: stone) -> bool                  // CRLF CRLF nos ultimos 4 bytes
```

`lib/ws_client.ofs`
```ofs
vein ws_connect(host: obsidian, port: stone, path: obsidian) -> stone
    // devolve fd apos handshake valido (prazo de 30 s), ou -1
vein ws_connect_ate(host: obsidian, port: stone, path: obsidian, prazo: stone) -> stone
vein ws_abre_tcp(host: obsidian, port: stone) -> stone
    // TCP com SO_RCVTIMEO e SO_SNDTIMEO de 10 s; -1 se falhar
vein ws_client_send(fd: stone, opcode: stone, payload: *stone, len: stone) -> stone
    // frame mascarado (cliente); 0 = ok, -1 = erro
vein ws_client_close(fd: stone) -> void
    // close 1000 mascarado e fecha o socket
```

Exemplo de uso (validado com `tests/servidor_eco.ofs`):

```ofs
attach {F:lib/ws_server.ofs}

vein eco(fd: stone, opcode: stone, payload: *stone, len: stone) -> void {
    ws_send_frame(fd, opcode, payload, len, 0, 0);
}

core main() {
    ws_serve("127.0.0.1", 9001, 8, eco);
}
```

## Consequencias

- Um unico modulo de bytes (`ws_bytes`) concentra o acesso inseguro a memoria, o que facilita auditoria e testes.
- O servidor fica sequencial: adequado para testes e desenvolvimento em loopback, insuficiente para uso com varios clientes simultaneos.
- Depender de `ofsweb` reaproveita o parser HTTP, mas torna `ws_server` dependente da versao do pacote irmao.
- O handshake fica fora do fluxo normal do ofsweb: qualquer evolucao do ofsweb (hook de upgrade) pode substituir o laco proprio no futuro.
- Mensagens fragmentadas e UTF-8 ficam de fora: clientes que fragmentam (raros em mensagens pequenas) recebem close 1002.

## Alternativas descartadas

1. Hook de upgrade no ofsweb (handler que recebe o socket e responde 101). Descartada nesta etapa: exige mudanca no ofsweb, fica para depois conforme combinado.
2. Copiar o parser HTTP para o websocket. Descartada: duplica limites e tratamento de NUL e Content-Length.
3. Usar `send_all` do ofsweb para frames. Descartada: usa `strlen`, nao serve a binario com zero.
4. Usar `tcp_recv` de net.ofs para frames. Descartada: devolve obsidian truncado em NUL.
5. Servidor multiconexao agora. Descartada: depende de `plume`/`conduit`, ainda nao avaliados.
6. Um unico modulo para tudo. Descartada: mistura criptografia, framing e socket, e impede testar SHA-1 e Base64 isoladamente.

## Riscos

| Severidade | Risco | Mitigacao |
|---|---|---|
| Alta | Aritmetica de 32 bits em `stone` (64 bits): somas e rotacoes sem `& 4294967295` produzem hash errado sem erro visivel. | Mascara em toda soma e rotacao; vetores SHA-1 e teste com 55/56/63/64 bytes. |
| Alta | Servidor sequencial: um cliente parado bloqueia todos os outros. | `set_recv_timeout` por conexao; limitacao documentada; multiconexao em ADR futura. |
| Alta | NUL em obsidian: payload binario ou com zero e truncado se passar por obsidian. | Frames e payloads somente em `*stone` com comprimento explicito; obsidian apenas para handshake e testes. |
| Media | `ofs_alloc` nao zera memoria: cabecalho ou buffer com lixo. | `ws_zero` antes de usar; testes com buffer sujo. |
| Media | Mascara do cliente precisa ser imprevisivel (RFC). Nao sabemos se a stdlib OFS tem fonte de aleatoriedade. | Verificar antes de implementar (getrandom ou /dev/urandom). Para os testes de loopback um valor fixo basta. |
| Media | Sem validacao de UTF-8 e sem fragmentacao: desvio da RFC. | Documentado em "fora da v1". |
| Media | Vazamento de socket em caminhos de erro (sem `finally`). | Fechar o fd em todo ramo de saida do laco de conexao; teste de erro para cada ramo. |
| Baixa | Acoplamento ao pacote `ofsweb` (versao, caminho do `attach`). | Caminho relativo documentado; contrato limitado a `parse` e `header`. |
| Baixa | Ordem de bytes errada em comprimentos de 16/64 bits. | Funcoes `ws_put16be`/`ws_put64be` com testes de vetor. |

## Validacao desta etapa

- Verificado nos arquivos: todas as linhas citadas na analise T01 (sha256.ofs, net.ofs, ofsweb_sock.ofs, ofsweb.ofs) conferem.
- Vetores SHA-1, Accept da RFC 6455 e Base64 conferidos contra os valores de referencia.
- T03: o codigo compila com `ofs check` e a suite `bash tests/run.sh` passa (ver README, secao Testes). A sintaxe das assinaturas e do exemplo foi validada pelo compilador OFS.
