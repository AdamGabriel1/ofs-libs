# radical-pt

Reduz palavras do português a um radical, pelo algoritmo publicado do projeto Snowball. Serve para que "cidade" e "cidades" caiam no mesmo lugar em uma busca.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {radical_pt}`.

```ofs
attach {F:../lib/radical_pt.ofs}

core main() {
    echo(radical_pt("cidades"));                         // cidad
    echo(radical_pt("rapidamente"));                     // rapid
    echo(radical_mesmo("organizado", "organização"));    // true
}
```

## API

| Função | O que faz |
|---|---|
| `radical_pt(palavra: obsidian) -> obsidian` | Radical de uma palavra em portugues, em minusculas e com acentos. Maiusculas sao convertidas; texto com espaco nao faz sentido aqui. |
| `radical_mesmo(a: obsidian, b: obsidian) -> bool` | Duas palavras tem o mesmo radical? |

## Notas

- Os testes comparam com a saída da implementação de referência (`snowballstemmer`).

## Limites

- O radical pode não ser uma palavra e às vezes junta palavras diferentes ou separa parentes ("organizações" e "organização" não coincidem). É assim no algoritmo original.
- Precisa dos acentos: "organizacao" não é reduzida como "organização".

## Testes

```bash
bash pacotes/radical-pt/tests/run.sh
```

## Dependências

Nenhum outro pacote.
