# ADR 0001: Escopo do cliente HTTP

- Status: aceita
- Pacote: `pacotes/http-cliente/`

## Decisoes

1. **Sem TLS.** O pacote fala so `http://`. TLS exige biblioteca criptografica (OpenSSL ou equivalente) e
   verificacao de certificado; isso fica para um pacote proprio. URLs `https://` devolvem `url_invalida`.
2. **Socket pela stdlib do `net` e `xenolith`.** `net.tcp_connect_host` faz a conexao; o prazo de envio e de
   recebimento vem de `SO_RCVTIMEO`/`SO_SNDTIMEO` com precisao de milissegundos, aplicados pelo proprio pacote.
   Sem dependencia de `ofsweb`.
3. **Prazo por operacao, nao total.** Um prazo total exigiria `sock.mono_ms` e recalculo a cada recv. Por ora
   o prazo por operacao cobre o caso de servidor parado. Upgrade: prazo total se houver caso real.
4. **Connect com 15 s fixos.** O `net` nao expoe o prazo de connect por chamada. Upgrade: aceitar um prazo
   de connect quando o `net` oferecer essa opcao.
5. **Sem chunked** (mudou na 0.1.1: `chunked` passou a ser decodificado para `oauth2` e `s3`). Resposta com `Transfer-Encoding` gera erro explicito em vez de corpo cru. Upgrade: decodificar
   chunked quando um consumidor precisar.
6. **Corpo textual.** O corpo e um `obsidian`; bytes NUL truncam. Upgrade: corpo binario quando houver
   consumidor de arquivos.
7. **Sem keep-alive.** Todo pedido envia `Connection: close`.
8. **Redirecionamento limitado.** Segue 301, 302, 303, 307 e 308 com `max_redir` explicito, sem padrao escondido.

## Consequencias

- Testes rodam so em loopback com servidor falso OFS; nenhum teste depende de internet.
