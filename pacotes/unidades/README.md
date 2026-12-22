# unidades

Conversão entre unidades de medida da mesma dimensão, com erro claro quando as dimensões não batem.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {unidades}`.

```ofs
attach {F:../lib/unidades.ofs}

core main() {
    forge r: UniRes = uni_converte(42.195, "km", "mi");
    if (r.ok) { echo(r.valor); }
    echo(uni_converte(25.0, "C", "F").valor);       // 77
    echo(uni_converte(1.0, "kg", "m").erro);        // kg mede massa e m mede comprimento
}
```

## API

| Função | O que faz |
|---|---|
| `uni_def(u: obsidian) -> UniDef` | Definicao da unidade: dimensao, fator para a base e deslocamento (base = (valor + desloca) * fator). ok=false se desconhecida. |
| `uni_converte(valor: crystal, de: obsidian, para: obsidian) -> UniRes` | Converte `valor` de uma unidade para outra. ok=false com unidade desconhecida, dimensoes diferentes ou temperatura abaixo do zero absoluto. |

Tipos:

```ofs
monolith UniRes { ok: bool  erro: obsidian  valor: crystal }
monolith UniDef { ok: bool  dim: obsidian  fator: crystal  desloca: crystal }
```

## Notas

- Unidades: `m km cm mm um nm pol pe jarda mi nmi`, `kg g mg ug t lb oz arroba`, `s ms us ns min h dia semana`, `m2 km2 cm2 mm2 ha acre pe2 alqueire-sp alqueire-mg`, `m3 L mL cm3 pe3 gal gal-uk xicara-us`, `m/s km/h mi/h no`, `b B kb Mb Gb kB MB GB TB KiB MiB GiB TiB`, `J kJ MJ cal kcal Wh kWh BTU`, `W kW MW cv hp`, `Pa kPa MPa bar mbar atm mmHg psi`, `rad grau volta`, `K C F`.

## Limites

- Resultado em ponto flutuante. Para dinheiro, use `moeda`.
- Não interpreta unidades compostas (`kg*m/s2`) nem prefixos arbitrários.

## Testes

```bash
bash pacotes/unidades/tests/run.sh
```

## Dependências

Nenhum outro pacote.
