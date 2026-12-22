# busca-texto

Índice invertido em memória com ordenação por relevância BM25. Ignora acentos, caixa e palavras vazias do português e, por padrão, reduz as palavras ao radical.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {busca_texto}`.

```ofs
attach {F:../lib/busca_texto.ofs}

core main() {
    forge i: BuscaIndice = busca_novo();
    busca_inclui(i, "pao", "Receita de pão caseiro com fermento natural");
    busca_inclui(i, "bolo", "Receita de bolo de cenoura");
    forge l_a1 = busca(i, "receitas de pães ou pão"); forge i_a1: stone = 0; while (i_a1 < ofs_array_len(l_a1)) { forge a = l_a1[i_a1]; i_a1 = i_a1 + 1; echo(a.id); }     // pao, bolo
}
```

## API

| Função | O que faz |
|---|---|
| `busca_novo(radical: bool = true) -> BuscaIndice` | Indice vazio. Com `radical`, "cidades" encontra "cidade". |
| `busca_inclui(i: BuscaIndice, id: obsidian, texto: obsidian) -> void` | Inclui um documento. Se o id ja existir, substitui o texto. |
| `busca_remove(i: BuscaIndice, id: obsidian) -> bool` | Tira um documento da busca. false se o id nao existir. O espaco das listas so volta com um indice novo. |
| `busca_tamanho(i: BuscaIndice) -> stone` | Quantos documentos ha no indice. |
| `busca(i: BuscaIndice, consulta: obsidian, max: stone = 10, todos: bool = false) -> Array<BuscaAchado>` | Documentos com pelo menos um termo da consulta (ou todos, com `todos`), do mais relevante para o menos, ate `max`. Empate fica na ordem de inclusao. |

Tipos:

```ofs
monolith BuscaIndice { radical: bool  ids: Array<obsidian>  ativo: Array<bool>  tamanhos: Array<stone>  total: stone  vivos: stone  pos: Map<obsidian, stone>  termos: Map<obsidian, stone>  docs: Array<Array<stone>>  freqs: Array<Array<stone>> }
monolith BuscaAchado { id: obsidian  nota: crystal }
```

## Limites

- Só em memória, sem gravar em disco. Não busca frase exata nem corrige erro de digitação (veja `levenshtein`).
- Remover ou substituir documentos não devolve o espaço das listas. Refaça o índice se isso acontecer muito.

## Testes

```bash
bash pacotes/busca-texto/tests/run.sh
```

## Dependências

Pacotes: `radical-pt`, `tokenizador`.
