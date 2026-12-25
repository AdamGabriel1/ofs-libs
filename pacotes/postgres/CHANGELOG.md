# Changelog

## 0.1.2 — 2026-12-25

- Passa a usar `hmac`, `codificacao` 1.0.

## 0.1.1 — 2026-12-25

- Escrever numa conexão que o servidor fechou devolve erro, em vez de encerrar o processo com `SIGPIPE`.

## 0.1.0

- Primeira versão. Cliente PostgreSQL pelo protocolo de rede 3.0: consultas com parametros, transacoes, SCRAM e MD5.
