# Changelog — cron

## 0.1.0 (beta)

- Primeira versão: parser de expressões cron de 5 campos (`*`, listas, intervalos, passos `*/n` e `a-b/n`).
- `cron_proximo` calcula o próximo disparo estrito a partir de um instante UTC; `cron_parse` valida a expressão.
- Somente UTC, sem base de fusos. Regra POSIX de dia-do-mês OU dia-da-semana.
