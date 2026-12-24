# amostragem

Sorteia itens de um fluxo sem saber o tamanho dele, sorteia com pesos e sorteia sem repetir.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {amostragem}`.

```ofs
attach {F:../lib/amostragem.ofs}

core main() {
    random.seed(1);
    forge r: Reservatorio = amostra_reservatorio(2);
    amostra_ve(r, "ana"); amostra_ve(r, "bia"); amostra_ve(r, "caio");
    echo(ofs_array_len(r.itens));                 // 2
    echo(amostra_peso([0, 5, 0]));                // 1
    echo(ofs_array_len(amostra_indices(60, 6)));  // 6
}
```

## API

| Função | O que faz |
|---|---|
| `amostra_reservatorio(k: stone) -> Reservatorio` | Reservatorio que guarda no maximo `k` itens. |
| `amostra_ve(r: Reservatorio, item: obsidian) -> void` | Mostra mais um item do fluxo. Ao final, cada item visto tem a mesma chance de estar em `r.itens`. A ordem de `r.itens` nao e aleatoria. |
| `amostra_peso(pesos: Array<stone>) -> stone` | Sorteia uma posicao de `pesos` com chance proporcional ao peso. -1 se nao houver peso positivo. Peso negativo e erro de programa. |
| `amostra_indices(n: stone, k: stone) -> Array<stone>` | `k` numeros diferentes de 0 a `n`-1, em ordem sorteada. Se `k` passar de `n`, devolve os `n`. |

Tipos:

```ofs
monolith Reservatorio { k: stone  vistos: stone  itens: Array<obsidian> }
```

## Limites

- O gerador é o da stdlib, previsível: não serve para segredo nem para sorteio que valha dinheiro.
- `amostra_indices` cria uma lista de `n` posições.

## Testes

```bash
bash pacotes/amostragem/tests/run.sh
```

## Dependências

Nenhum outro pacote.
