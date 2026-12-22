# numero-extenso

Números por extenso em português do Brasil: cardinais (com gênero), ordinais e valores em reais.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {numero_extenso}`.

```ofs
attach {F:../lib/numero_extenso.ofs}

core main() {
    echo(extenso(1234));                  // mil duzentos e trinta e quatro
    echo(extenso(2002, true) + " casas"); // duas mil e duas casas
    echo(extenso_reais(150075));          // mil e quinhentos reais e setenta e cinco centavos
    echo(extenso_ordinal(42) + " lugar"); // quadragésimo segundo lugar
}
```

## API

| Função | O que faz |
|---|---|
| `extenso(n: stone, feminino: bool = false) -> obsidian` | Cardinal: 1234 -> "mil duzentos e trinta e quatro". Com `feminino`, usa "uma", "duas", "duzentas"... (ex.: duas mil casas). |
| `extenso_reais(centavos: stone) -> obsidian` | Valor em centavos por extenso, em reais: 150 -> "um real e cinquenta centavos". |
| `extenso_ordinal(n: stone, feminino: bool = false) -> obsidian` | Ordinal de 1 a 1999: 21 -> "vigésimo primeiro". Vazio fora da faixa. |

## Notas

- O "e" entre grupos só aparece antes do último, quando ele é menor que cem ou centena exata: "mil e duzentos", mas "mil duzentos e trinta".

## Limites

- Ordinais só de 1 a 1999. Escreve "quatorze"; "catorze" também é correto, mas não há opção para trocar.

## Testes

```bash
bash pacotes/numero-extenso/tests/run.sh
```

## Dependências

Nenhum outro pacote.
