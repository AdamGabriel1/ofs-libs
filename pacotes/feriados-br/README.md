# feriados-br

Feriados nacionais do Brasil, datas móveis ligadas à Páscoa e cálculo de dias úteis, com espaço para feriados estaduais e municipais.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {feriados_br}`.

```ofs
attach {F:../lib/feriados_br.ofs}

core main() {
    cycle (f in fer_lista(2027)) {
        if (f.nacional) { echo(f.data + "  " + f.nome); }
    }
    forge municipais: Array<obsidian> = ["2027-01-25"];
    echo(fer_soma_uteis("2027-01-22", 1, municipais));             // 2027-01-26
    echo(fer_conta_uteis("2027-01-01", "2027-01-31", municipais)); // 19
}
```

## API

| Função | O que faz |
|---|---|
| `fer_pascoa(ano: stone) -> obsidian` | Domingo de Pascoa do ano (algoritmo de Meeus/Jones/Butcher). Vazio fora de 1583..9999. |
| `fer_lista(ano: stone) -> Array<Feriado>` | Feriados do ano em ordem de data. `nacional` e false nos pontos facultativos (Carnaval, Quarta de Cinzas e Corpus Christi). Valido para a lei vigente desde 1981; a Consciencia Negra entra a partir de 2024 (Lei 14.759/2023). |
| `fer_nome(data: obsidian, facultativos: bool = false) -> obsidian` | Nome do feriado nacional na data, ou "" se nao for. Pontos facultativos so contam com `facultativos`. |
| `fer_dia_semana(data: obsidian) -> stone` | Dia da semana: 0 = domingo ... 6 = sabado; -1 para data invalida. |
| `fer_dia_util(data: obsidian, extras: Array<obsidian>, facultativos: bool = false) -> bool` | A data e dia util (segunda a sexta, fora de feriado nacional)? `extras` soma datas ISO de feriados estaduais e municipais. |
| `fer_soma_uteis(data: obsidian, n: stone, extras: Array<obsidian>, facultativos: bool = false) -> obsidian` | Data que fica n dias uteis depois (ou antes, se n < 0) da data dada, sem contar ela. Com n = 0, a propria data se for util ou o proximo dia util. Vazio para data invalida. |
| `fer_conta_uteis(de: obsidian, ate: obsidian, extras: Array<obsidian>, facultativos: bool = false) -> stone` | Quantos dias uteis ha no intervalo fechado [de, ate]. -1 para data invalida; 0 se ate < de. |

Tipos:

```ofs
monolith Feriado { data: obsidian  nome: obsidian  nacional: bool }
```

## Limites

- A lista segue a legislação atual. Para anos antigos, feriados que já existiram ou foram deslocados por lei não aparecem.
- Feriados estaduais e municipais não vêm embutidos: passe-os em `extras`.

## Testes

```bash
bash pacotes/feriados-br/tests/run.sh
```

## Dependências

Pacotes: `datas`.
