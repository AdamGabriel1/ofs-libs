# Changelog

## 0.1.2 — 2026-12-25

- Acusa resposta truncada (usa `http-cliente` 0.1.2).

## 0.1.1 — 2026-12-23

- Carrega o `http-cliente` por caminho relativo, como os demais pacotes, e não mais o que estiver instalado em `~/.ofs/libs`.
- Aceita respostas `chunked` (vem do `http-cliente` 0.1.1).
- `Content-Length` vai em todo pedido que não seja GET (antes só em POST).

## 0.1.0 — 2026-12-14 (beta)

- Primeira versão, fora do registro.
- Cliente HTTPS/1.1 com OpenSSL do sistema (GET e POST), estende `http-cliente`.
