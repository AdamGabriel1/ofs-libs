# Changelog

## 0.1.2 — 2026-12-25

- Resposta com menos bytes que o `Content-Length` é erro `resposta_truncada`.

## 0.1.1 — 2026-12-23

- Decodifica `Transfer-Encoding: chunked`. Antes a resposta virava o erro `chunked_nao_suportado`, que deixou de existir; pedaço malformado ou cortado agora é `chunked_invalido`.
- `Content-Length` vai em todo pedido que não seja GET (antes só em POST).

## 0.1.0

- Cliente HTTP/1.1 em texto: `http.obter` (GET) e `http.enviar` (POST).
- Cabecalhos de pedido com validacao (CR/LF recusados).
- Prazo por operacao em milissegundos (SO_RCVTIMEO/SO_SNDTIMEO); o connect usa o prazo fixo de 15 s do `net`.
- Redirecionamento 301, 302, 303, 307 e 308 com limite de saltos (`max_redir`).
- Resposta com erro explicito por string (`erro`), sem excecao.
- Testes contra servidor falso em loopback, com porta livre escolhida por `tests/run.sh`.
