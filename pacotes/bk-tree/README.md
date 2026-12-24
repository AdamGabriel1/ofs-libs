# bk-tree

Acha as palavras parecidas com outra, como em um corretor ortográfico, sem comparar com o dicionário inteiro.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {bk_tree}`.

```ofs
attach {F:../lib/bk_tree.ofs}

core main() {
    forge a: BkTree = bk_nova();
    forge lista4: Array<obsidian> = ["casa", "caso", "carro", "mesa"];
    cycle (p in lista4) { bk_poe(a, p); }
    forge lista: Array<BkAchado> = bk_busca(a, "cassa", 1);
    forge i_x: stone = 0;
    while (i_x < ofs_array_len(lista)) {
        forge x: BkAchado = lista[i_x];
        i_x = i_x + 1; echo(x.palavra, " ", x.distancia); }    // casa 1
}
```

## API

| Função | O que faz |
|---|---|
| `bk_nova() -> BkTree` | Arvore vazia. |
| `bk_poe(a: BkTree, palavra: obsidian) -> bool` | Inclui uma palavra. false se ela ja estava. |
| `bk_tamanho(a: BkTree) -> stone` | Quantas palavras ha na arvore. |
| `bk_busca(a: BkTree, alvo: obsidian, max: stone) -> Array<BkAchado>` | Palavras a ate `max` edicoes de `alvo`, da mais proxima para a mais distante. |

Tipos:

```ofs
monolith BkTree { palavra: Array<obsidian>  dist: Array<stone>  filho: Array<stone>  irmao: Array<stone> }
monolith BkAchado { palavra: obsidian  distancia: stone }
```

## Limites

- Não remove palavras.
- O ganho cai quando a distância máxima é grande perto do tamanho das palavras.

## Testes

```bash
bash pacotes/bk-tree/tests/run.sh
```

## Dependências

- `levenshtein`
