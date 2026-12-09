# cron

Parser de expressões cron de 5 campos (`minuto hora dia-do-mes mes dia-da-semana`) e cálculo do próximo disparo.

> **Fuso: somente UTC.** Todos os instantes são segundos desde `1970-01-01T00:00:00Z`. Não há base de fusos horários: uma expressão como `0 9 * * *` dispara às 09:00 UTC, nunca às 09:00 locais. Quem precisa de horário local converte antes, fora deste pacote.

- Código: `lib/`. Entrada: `lib/cron.ofs`.
- Testes: `bash pacotes/cron/tests/run.sh`.
- Depende de `chrono` (stdlib do ofs). Sem outras dependências.
- Estado: beta, versão 0.1.0.
- Licença: Apache 2.0 (`LICENSE`).

## Sintaxe

Cada campo aceita `*`, valores, listas `a,b`, intervalos `a-b`, passos `*/n` e `a-b/n`.

| Campo | Faixa |
|---|---|
| minuto | 0-59 |
| hora | 0-23 |
| dia-do-mes | 1-31 |
| mes | 1-12 |
| dia-da-semana | 0-7 (0 e 7 = domingo, 6 = sábado) |

Não há nomes (`JAN`, `MON`).

## Uso

```
attach {cron}
core main() {
    forge r: CronRes = cron_proximo("*/15 * * * *", chrono.unix());
    if (r.ok) { echo(chrono.format(r.instante, "%Y-%m-%d %H:%M:%S UTC")); }
    else { echo(r.erro); }
}
```

- `cron_proximo(expr, t)`: primeiro disparo **estritamente depois** de `t` (segundos UTC). Devolve `CronRes { ok, instante, erro }`.
- `cron_parse(expr)`: valida a expressão e devolve `Cron { ok, erro, ... }`.

Expressão inválida, instante negativo ou expressão sem disparo em 400 anos devolvem `ok = false` com mensagem em `erro`.

## Regra de dia

Se dia-do-mês e dia-da-semana são ambos restritos (não começam com `*`), casa quando **qualquer um** casa (comportamento POSIX). Se um dos dois começa com `*`, os dois precisam casar.

## Limites

- Só UTC (ver acima).
- Sem `a/n` (passo sem intervalo) e sem nomes de mês ou dia.
- A busca vai até 400 anos à frente (um ciclo gregoriano). Expressões impossíveis, como `0 0 31 2 *`, devolvem erro.
