# tabela

Impressão de tabelas alinhadas no terminal: grade ASCII com `+ - |`, cabeçalho opcional e alinhamento à esquerda ou à direita por coluna.

- Código: `lib/`. Entrada: `lib/tabela.ofs`.
- Testes: `bash pacotes/tabela/tests/run.sh`.
- Estado: beta, versão 0.1.0.
- Licença: Apache 2.0 (`LICENSE`).

## Uso

Uma tabela é descrita por um cabeçalho, um array plano de células (linha a linha) e o número de colunas:

```
forge cab: Array<obsidian> = ["nome", "qtd"];
forge celulas: Array<obsidian> = ["ana", "1", "bruno", "12"];
forge alin: Array<stone> = [0, 1];           // 0 = esquerda, 1 = direita
tabela_imprime(cab, celulas, 2, alin);
```

`tabela_renderiza` devolve o texto em vez de imprimir. Ambas aceitam cabeçalho vazio (sem linha separadora). `tabela_imprime` com entrada inválida imprime uma linha vazia (`echo("")`).

## Limites

- Sem array de arrays: as células são fatiadas por `linha * ncols + coluna`.
- Largura conta caracteres UTF-8 (bytes que não são continuação), não largura visual: caracteres de largura dupla (CJK, emoji) ocupam uma coluna a menos do que na tela.
- Célula com `\n` ou `\t` quebra a grade: o caractere conta como largura 1 e sai literal, então a linha vira duas e as bordas não fecham. Limpe as células antes de passar.
- Sem quebra de linha automática, truncamento, cores ou bordas duplas.
- Entradas inválidas (zero colunas, células que não fecham linhas, cabeçalho com outro número de colunas) devolvem texto vazio.
- Não depende de `cli`: a biblioteca gera texto e não lê argumentos.
