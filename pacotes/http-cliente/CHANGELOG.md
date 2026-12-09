# Changelog

## 0.1.0

- Cliente HTTP/1.1 em texto: `http.obter` (GET) e `http.enviar` (POST).
- Cabecalhos de pedido com validacao (CR/LF recusados).
- Prazo por operacao em milissegundos (SO_RCVTIMEO/SO_SNDTIMEO); o connect usa o prazo fixo de 15 s do `net`.
- Redirecionamento 301, 302, 303, 307 e 308 com limite de saltos (`max_redir`).
- Resposta com erro explicito por string (`erro`), sem excecao.
- Testes contra servidor falso em loopback, com porta livre escolhida por `tests/run.sh`.
