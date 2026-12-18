# fila-trabalhos

Fila de trabalhos em memória, com trabalhadores, tentativas e agendamento. Reaproveita `retry` (tentativas com backoff) e `cron` (agendamento recorrente, UTC). Sem Redis: a fila vive no processo.

- Código: `lib/`. Entrada: `lib/fila_trabalhos.ofs`.
- Testes: `bash pacotes/fila-trabalhos/tests/run.sh`.
- Estado: beta. Dependências internas: `colecoes`, `retry`, `cron` (sem terceiros).

## Uso

```
attach {F:lib/fila_trabalhos.ofs}
forge f: Fila = trabalhos.nova();
trabalhos.envia(f, "job-1");                              // roda no proximo processa
trabalhos.agenda(f, "unico", 1800000000);                 // roda quando o instante UTC chegar
forge ag: AgendaRes = trabalhos.agenda_cron(f, "*/5 * * * *", "limpeza", agora);
trabalhos.processa(f, agora, 3, 100, meu_trabalhador);    // ate 3 tentativas, backoff base 100 ms
forge falhou: Array<obsidian> = trabalhos.falhas(f);
```

`meu_trabalhador` tem a forma `vein(obsidian) -> bool`: devolve `true` em sucesso.

## Regras

- Nada roda sozinho. `processa` recebe o instante atual (segundos UTC desde 1970), o que deixa o agendamento testável.
- `processa` vence os agendados com `quando <= agora`, depois executa a fila na ordem de entrada e devolve quantos itens processou.
- Trabalho que esgota as tentativas vai para `falhas(f)`; não é descartado em silêncio.
- Agendamento recorrente (`agenda_cron`) acompanha a expressão de 5 campos do pacote `cron`. Expressão inválida devolve `ok = false` com `erro`.
- `pendentes(f)` conta prontos e agendados, sem contar falhas.

## Limites

- Síncrono e em memória: se o processo cair, a fila some.
- Um trabalhador não pode chamar `processa` na mesma fila (o estado de tentativa é global do pacote).
- Recorrente atrasado roda uma vez no tick, sem recuperar as ocorrências perdidas.
- Entre agendados vencidos ao mesmo tempo, a ordem não é garantida.
- Cron só em UTC.
