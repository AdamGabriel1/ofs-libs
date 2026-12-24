# rope

Guarda um texto grande em pedaços, para inserir e remover no meio sem copiar tudo. É a base de um editor.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {rope}`.

```ofs
attach {F:../lib/rope.ofs}

core main() {
    forge r: Rope = rope_novo("primeira linha\nsegunda linha\n");
    rope_insere(r, rope_inicio_linha(r, 1), "linha nova\n");
    echo(rope_linha(r, 1));    // linha nova
    rope_remove(r, 0, 9);
    echo(rope_texto(r));
}
```

## API

| Função | O que faz |
|---|---|
| `rope_novo(texto: obsidian = "") -> Rope` | Rope com um texto inicial. |
| `rope_tamanho(r: Rope) -> stone` | Tamanho em bytes. |
| `rope_linhas(r: Rope) -> stone` | Quantas linhas ha: o numero de quebras mais 1. |
| `rope_insere(r: Rope, p: stone, s: obsidian) -> void` | Insere `s` na posicao `p`. Fora do texto e erro de programa. Cuidado para nao cair no meio de um caractere acentuado. |
| `rope_remove(r: Rope, p: stone, n: stone) -> void` | Remove `n` bytes a partir de `p`. |
| `rope_trecho(r: Rope, p: stone, n: stone) -> obsidian` | `n` bytes a partir de `p`. |
| `rope_texto(r: Rope) -> obsidian` | O texto inteiro. |
| `rope_inicio_linha(r: Rope, l: stone) -> stone` | Posicao em que comeca a linha `l`, contando de 0. -1 se nao existir. |
| `rope_linha(r: Rope, l: stone) -> obsidian` | Texto da linha `l`, contando de 0, sem a quebra. "" se nao existir. |

Tipos:

```ofs
monolith Rope { raiz: stone  esq: Array<stone>  dir: Array<stone>  prio: Array<stone>  tam: Array<stone>  linhas: Array<stone>  txt: Array<obsidian>  livres: Array<stone>  sorte: stone }
```

## Limites

- Posições em bytes: cortar no meio de um caractere acentuado estraga o caractere.
- Sem desfazer.
- Muitas remoções pequenas deixam pedaços curtos, que não são reunidos.

## Testes

```bash
bash pacotes/rope/tests/run.sh
```

## Dependências

Nenhum outro pacote.
