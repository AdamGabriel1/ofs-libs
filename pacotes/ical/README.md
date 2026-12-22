# ical

Lê e escreve calendários `.ics` (RFC 5545): eventos com hora, com fuso ou de dia inteiro, alarmes, exceções e recorrências. `ical_ocorrencias` calcula as datas de uma `RRULE`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ical}`.

```ofs
attach {F:../lib/ical.ofs}

core main() {
    forge c: Ical = ical_novo("Trabalho");
    forge e: IcalEvento = ical_evento("reuniao-1@exemplo.com", "Reunião semanal", 1767607200, 1767610800);   // 2026-01-05 10:00 UTC
    e.rrule = "FREQ=WEEKLY;COUNT=3";
    e.alarme_min = 15;
    ofs_array_push(c.eventos, e);
    forge lido: Ical = ical_ler(ical_escreve(c, chrono.unix()));
    if (!lido.ok) { echo(lido.erro); return; }
    cycle (t in ical_ocorrencias(lido.eventos[0], 0, 1800000000).inicios) { echo(chrono.format(t, "%Y-%m-%d %H:%M")); }
}
```

## API

| Função | O que faz |
|---|---|
| `ical_novo(nome: obsidian) -> Ical` | Calendario vazio. |
| `ical_evento(uid: obsidian, titulo: obsidian, inicio: stone, fim: stone) -> IcalEvento` | Evento com inicio e fim em segundos UTC. Preencha os demais campos: `fuso` (TZID, vazio = UTC), `dia_inteiro`, `rrule`, `alarme_min` (minutos antes, -1 = sem alarme). |
| `ical_data(s: obsidian) -> IcalData` | Le "20260131" ou "20260131T120000" (com Z no fim se for UTC). |
| `ical_duracao(s: obsidian) -> stone` | Duracao RFC 5545 ("PT1H30M", "-PT15M", "P2D", "P1W") em segundos; -999999999 se invalida. |
| `ical_escreve(c: Ical, gerado: stone) -> obsidian` | Texto .ics do calendario. `gerado` e o DTSTAMP, em segundos UTC (use chrono.unix()). |
| `ical_ler(texto: obsidian) -> Ical` | Le um .ics. Evento sem fim ganha fim pela DURATION, um dia (dia inteiro) ou o proprio inicio. Com TZID, `inicio` e `fim` sao a hora local contada como se fosse UTC. ok=false com linha malformada, data invalida ou bloco sem fim. |
| `ical_ocorrencias(e: IcalEvento, de: stone, ate: stone, max: stone = 1000) -> IcalDatas` | Inicios do evento no intervalo [de, ate), com RRULE e EXDATE aplicados, no maximo `max`. Entende FREQ DAILY a YEARLY, INTERVAL, COUNT, UNTIL, BYDAY, BYMONTHDAY, BYMONTH, BYSETPOS e WKST; o resto da ok=false em vez de datas erradas. |

Tipos:

```ofs
monolith IcalEvento { uid: obsidian  titulo: obsidian  descricao: obsidian  local: obsidian  url: obsidian  inicio: stone  fim: stone  dia_inteiro: bool  fuso: obsidian  rrule: obsidian  exceto: Array<stone>  alarme_min: stone  situacao: obsidian }
monolith Ical { ok: bool  erro: obsidian  nome: obsidian  eventos: Array<IcalEvento> }
monolith IcalData { ok: bool  t: stone  dia: bool  utc: bool }
monolith IcalDatas { ok: bool  erro: obsidian  inicios: Array<stone> }
```

## Notas

- As recorrências dos testes foram comparadas com as do `python-dateutil`.

## Limites

- Não converte fusos. Em evento com `TZID`, `inicio` e `fim` são a hora local contada como se fosse UTC; use `data-hora-fuso` para converter.
- Tarefas, diários e blocos `VTIMEZONE` são ignorados na leitura. Na escrita com fuso, o bloco `VTIMEZONE` não é gerado: agendas comuns reconhecem nomes IANA mesmo assim, mas a RFC pede o bloco.
- `FREQ` abaixo de `DAILY`, `BYWEEKNO`, `BYYEARDAY`, `BYHOUR` e `RDATE` não são suportados. A regra não suportada devolve erro; `RDATE` é ignorado.

## Testes

```bash
bash pacotes/ical/tests/run.sh
```

## Dependências

Nenhum outro pacote.
