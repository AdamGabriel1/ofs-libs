# Changelog — cron

## 0.1.1 — 2026-12-25

- Dia que nunca cai nos meses pedidos (ex.: 31 de fevereiro) é recusado na leitura; antes a busca levava cerca de 22 s.

## 0.1.0 (beta)

- Primeira versão: parser de expressões cron de 5 campos (`*`, listas, intervalos, passos `*/n` e `a-b/n`).
- `cron_proximo` calcula o próximo disparo estrito a partir de um instante UTC; `cron_parse` valida a expressão.
- Somente UTC, sem base de fusos. Regra POSIX de dia-do-mês OU dia-da-semana.
