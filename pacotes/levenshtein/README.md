# levenshtein

Distância de edição (Levenshtein) e busca aproximada para OFS. Conta inserções, remoções e substituições de **caracteres Unicode** (não bytes), então `"João"` e `"Joao"` distam 1 e um emoji conta como um caractere.

Status: beta, 0.1.0. Sem dependências além do stdlib `utf8`.

## Uso

```ofs
attach {F:lib/levenshtein.ofs}

core main() {
    forge d: stone = levenshtein.distancia("kitten", "sitting");          // 3
    forge r: stone = levenshtein.distancia_ate("kitten", "sitting", 2);   // -1 (acima do limite)
    forge c: Array<obsidian> = levenshtein.proximos(["casa", "cama", "bola"], "casa", 1);  // ["casa", "cama"]
}
```

## API

| Função | Retorno | Descrição |
|---|---|---|
| `distancia(a, b)` | `stone` | Distância de edição exata. |
| `distancia_ate(a, b, limite)` | `stone` | A distância se for `<= limite`; senão `-1`. `limite` negativo devolve `-1`. Para cedo quando nenhuma célula pode mais ficar dentro do limite. |
| `proximos(lista, alvo, limite)` | `Array<obsidian>` | Itens de `lista` com distância para `alvo` `<= limite`, na ordem original. `limite` negativo devolve lista vazia. |

`-1` é o sinal de "acima do limite": distâncias reais nunca são negativas.

## Testes

```bash
bash pacotes/levenshtein/tests/run.sh
```

## Limites

- Complexidade O(n·m) em tempo e O(m) em memória (duas linhas de m+1 células), com n e m o tamanho em caracteres de `a` e `b`. O limite acelera o caso comum de textos parecidos, não a comparação de textos muito diferentes sem limite.
- `proximos` não ordena por distância; a ordem é a da lista. Ordenar fica a cargo de quem chama.
- Sem transposição (distância de Damerau-Levenshtein): `"ab"` para `"ba"` dá 2.

Decisão de escopo: `docs/adr/0001-escopo.md`. Licença Apache-2.0 (`LICENSE`).
