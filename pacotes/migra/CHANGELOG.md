# Changelog

## 0.1.2 — 2026-12-25

- Histórico com buraco é erro, em vez de pular migrações.
- `BEGIN IMMEDIATE` pega a trava de escrita já no início da migração.

## 0.1.1 — 2026-12-10

- `migra_atual` devolve erro quando `sqlite.step` retorna código diferente de 100 (ex.: `SQLITE_BUSY`); antes voltava versão 0 e reaplicava todas as migrações.
- README ganha seção de uso e API (`migra_aplica`, `MigraRes`).

## 0.1.0

- Primeira versão: Migracoes versionadas para sqlite, cada uma em transacao.
