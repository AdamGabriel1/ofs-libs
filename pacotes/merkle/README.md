# merkle

Resume uma lista em um hash e prova que um item faz parte dela sem mostrar os outros.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {merkle}`.

```ofs
attach {F:../lib/merkle.ofs}

core main() {
    forge m: Merkle = mk_novo(["nota 1", "nota 2", "nota 3"]);
    forge raiz: obsidian = mk_raiz(m);
    forge prova: Array<obsidian> = mk_prova(m, 1);
    echo(mk_confere(raiz, 3, 1, "nota 2", prova));    // true
    echo(mk_confere(raiz, 3, 1, "nota X", prova));    // false
}
```

## API

| Função | O que faz |
|---|---|
| `mk_folha(item: obsidian) -> obsidian` | Hash de um item: SHA-256 do byte 0 seguido do texto. O byte na frente impede que um no interno passe por item. |
| `mk_novo(itens: Array<obsidian>) -> Merkle` | Arvore a partir dos itens, na ordem. |
| `mk_poe(m: Merkle, item: obsidian) -> void` | Acrescenta um item no fim. As provas antigas deixam de valer para a raiz nova. |
| `mk_raiz(m: Merkle) -> obsidian` | Raiz da arvore. Sem itens, e o SHA-256 do texto vazio. |
| `mk_prova(m: Merkle, i: stone) -> Array<obsidian>` | Prova do item na posicao `i`: os hashes vizinhos, da folha para a raiz. Posicao fora da lista e erro de programa. |
| `mk_confere(raiz: obsidian, n: stone, i: stone, item: obsidian, prova: Array<obsidian>) -> bool` | Confere que `item` esta na posicao `i` da lista de `n` itens que tem essa raiz. A raiz e o `n` precisam vir de fonte confiavel; a prova, nao. |

Tipos:

```ofs
monolith Merkle { folhas: Array<obsidian> }
```

## Limites

- Só provas de inclusão; não há provas de consistência entre versões.
- Os itens são textos, sem byte 0.
- `mk_prova` recalcula a árvore a cada chamada.

## Testes

```bash
bash pacotes/merkle/tests/run.sh
```

## Dependências

- `hmac`
