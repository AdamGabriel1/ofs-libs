# data-hora-fuso

Converte entre UTC e a hora local de qualquer fuso IANA, com horário de verão e mudanças históricas, lendo o `tzdata` do sistema. Diz quando uma hora local se repete ou não existe.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {data_hora_fuso}`.

```ofs
attach {F:../lib/data_hora_fuso.ofs}

core main() {
    forge sp: Fuso = fuso_abre("America/Sao_Paulo");
    forge ny: Fuso = fuso_abre("America/New_York");
    if (!sp.ok || !ny.ok) { echo(sp.erro + ny.erro); return; }
    // reuniao as 14:00 em Sao Paulo no dia 1 de julho de 2024
    forge t: stone = fuso_instante(sp, 2024, 7, 1, 14);
    echo(fuso_iso(sp, t));      // 2024-07-01T14:00:00-03:00
    echo(fuso_iso(ny, t));      // 2024-07-01T13:00:00-04:00
}
```

## API

| Função | O que faz |
|---|---|
| `fuso_dias(ano: stone, mes: stone, dia: stone) -> stone` | Dias desde 1970-01-01 no calendario gregoriano. |
| `fuso_de_bytes(nome: obsidian, b: Array<stone>) -> Fuso` | Le um arquivo TZif ja em bytes. |
| `fuso_abre(nome: obsidian) -> Fuso` | Abre um fuso pelo nome IANA. Procura na pasta da variavel TZDIR ou em /usr/share/zoneinfo. ok=false explica o motivo. |
| `fuso_tipo(f: Fuso, utc: stone) -> FusoTipo` | Diferenca para UTC, verao e sigla que valem naquele instante. |
| `fuso_local(f: Fuso, utc: stone) -> FusoHora` | Hora local de um instante UTC. semana: 0 = domingo. |
| `fuso_utc(f: Fuso, ano: stone, mes: stone, dia: stone, hora: stone = 0, minuto: stone = 0, segundo: stone = 0) -> FusoUtc` | Instantes UTC de uma hora local. Com casos = 2 ha dois (`antes` e `depois`). Com casos = 0 a hora foi pulada: `antes` usa a diferenca anterior a virada e `depois` a posterior. |
| `fuso_instante(f: Fuso, ano: stone, mes: stone, dia: stone, hora: stone = 0, minuto: stone = 0, segundo: stone = 0) -> stone` | Instante UTC de uma hora local, sem surpresa: hora repetida vira a primeira; hora pulada avanca o tamanho do salto (02:30 vira 03:30). |
| `fuso_desloc_texto(d: stone) -> obsidian` | Diferenca para UTC em texto: "-03:00", ou com segundos nos fusos antigos ("-03:06:28"). |
| `fuso_iso(f: Fuso, utc: stone) -> obsidian` | Instante em ISO 8601 com a diferenca do fuso: "2024-07-01T09:00:00-03:00". |
| `fuso_proxima_mudanca(f: Fuso, utc: stone) -> stone` | Proxima mudanca de diferenca depois do instante, ou -1 se nao houver nos proximos dois anos. |

Tipos:

```ofs
monolith _FusoRegra { tem: bool  verao: bool  std: stone  dst: stone  nstd: obsidian  ndst: obsidian  ini: Array<stone>  fim: Array<stone> }
monolith Fuso { ok: bool  erro: obsidian  nome: obsidian  quando: Array<stone>  qual: Array<stone>  desloc: Array<stone>  dst: Array<bool>  sigla: Array<obsidian>  regra: _FusoRegra }
monolith FusoTipo { desloc: stone  verao: bool  sigla: obsidian }
monolith FusoHora { ano: stone  mes: stone  dia: stone  hora: stone  minuto: stone  segundo: stone  semana: stone  desloc: stone  verao: bool  sigla: obsidian }
monolith FusoUtc { casos: stone  antes: stone  depois: stone }
monolith _FusoTxt { s: obsidian  p: stone  ok: bool }
```

## Notas

- Os testes comparam milhares de instantes de vários fusos com o `zoneinfo` do Python.

## Limites

- O resultado é tão atual quanto o `tzdata` instalado: governos mudam as regras. Segundos intercalares são ignorados.
- `fuso_utc` supõe que um fuso não muda duas vezes em dois dias. As datas são do calendário gregoriano, também antes de 1582.

## Testes

```bash
bash pacotes/data-hora-fuso/tests/run.sh
```

## Dependências

Nenhum outro pacote. Pasta `/usr/share/zoneinfo` (pacote `tzdata`), ou outra indicada em `TZDIR`.
