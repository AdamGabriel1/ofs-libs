# Changelog

## 1.0.0 — 2026-12-25

- Primeira versão estável: a API só muda de forma incompatível numa 2.0.

## 0.1.1 — 2026-12-25

- Falta de memória ao montar tabelas vira erro, em vez de seguir com tabela incompleta.

## Não lançado

- Falta de memória na tabela CRC-32 (criada no primeiro uso) passa a ser tratada: `somas.crc32` devolve 4294967296 e `gzip` devolve erro 13.
