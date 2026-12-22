# tempo-relativo

Descreve instantes e durações em português: "há 3 minutos", "em 2 dias", "ontem", "1 h 30 min".

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {tempo_relativo}`.

```ofs
attach {F:../lib/tempo_relativo.ofs}

core main() {
    echo(trel(chrono.unix() - 300));                      // há 5 minutos
    echo(trel_entre(1700086400, 1700000000));             // em 1 dia
    echo(trel_duracao(5400));                             // 1 h 30 min
}
```

## API

| Função | O que faz |
|---|---|
| `trel_entre(t: stone, agora: stone) -> obsidian` | Quando `t` foi ou sera, visto de `agora`: "agora mesmo" (menos de 10 s), "há 5 minutos", "em 2 dias". Arredonda para baixo. |
| `trel(t: stone) -> obsidian` | Igual a `trel_entre`, com o relogio do sistema. |
| `trel_dia(t: stone, agora: stone, fuso: stone) -> obsidian` | Igual a `trel_entre`, mas usa "ontem", "hoje" e "amanhã" pelo dia do calendario. `fuso` e o deslocamento em segundos (Brasilia: -10800). |
| `trel_duracao(segundos: stone, partes: stone = 2) -> obsidian` | Duracao curta com ate `partes` unidades: 5400 -> "1 h 30 min". Negativa ganha "-". Zero e "0 s". |

## Limites

- Mês vale 30 dias e ano 365. Para datas exatas use `datas` ou `data-hora-fuso`.

## Testes

```bash
bash pacotes/tempo-relativo/tests/run.sh
```

## Dependências

Nenhum outro pacote.
