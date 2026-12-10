# diff

Diferença entre textos e linhas pelo algoritmo de Myers. Pensado para ferramentas como `ofstest` (mostrar o que mudou numa asserção) e `docsite` (comparar versões de páginas).

- Código: `lib/`. Entrada: `lib/diff.ofs`.
- Testes: `bash pacotes/diff/tests/run.sh`.
- Estado: beta. Sem dependências.
- Decisão de escopo: `docs/adr/0001-escopo.md`.

## Uso

```
attach {F:lib/diff.ofs}
forge ops: Array<DiffOp> = diff.diff_textos("a\nb\nc", "a\nB\nc");
forge u: Array<obsidian> = diff.unificado(ops, "antes.txt", "depois.txt", 3);
```

Também existe `diff.diff_linhas(a, b)`, que recebe duas listas de linhas (`Array<obsidian>`) já separadas.

## Operações

`diff_textos` e `diff_linhas` devolvem `Array<DiffOp>`, com `DiffOp { tipo: stone, texto: obsidian }`, na ordem do texto:

| Tipo | Função | Valor | Significado |
|---|---|---|---|
| igual | `diff.tipo_igual()` | 0 | linha presente nos dois textos |
| inserir | `diff.tipo_inserir()` | 1 | linha só no texto novo |
| remover | `diff.tipo_remover()` | 2 | linha só no texto antigo |

Aplicar as operações ao antigo, na ordem, gera o novo. `diff.tem_mudancas(ops)` diz se há algo além de "igual".

## Formato unificado

`diff.unificado(ops, rotulo_antes, rotulo_depois, contexto)` devolve `Array<obsidian>`, uma linha por elemento, sem quebra no final:

```
--- antes.txt
+++ depois.txt
@@ -4,5 +4,5 @@
 4
 5
-6
+seis
 7
 8
```

No cabeçalho `@@ -a,b +c,d @@`, `a` e `c` são o número da primeira linha do bloco em cada lado. O `contexto` é o número de linhas iguais antes e depois de cada mudança. Blocos cujo contexto se sobrepõe são fundidos. Num bloco só de inserção (`b` = 0), o GNU diff usa a linha anterior em `a`; aqui `a` é sempre a primeira linha do bloco.

## Textos e linhas

- `diff.linhas(texto)` divide por LF (10). `""` gera zero linhas. Um LF final não gera linha vazia extra.
- CR (`\r`) não é tratado. `"a\r\n"` difere de `"a\n"`.

## Limites

- Memória: o trace do Myers guarda cópias de `v`, com total de cerca de D² inteiros, onde D é o número de linhas inseridas mais removidas. Com diferenças pequenas (centenas de linhas) é desprezível. Com D na casa de milhares, cresce rápido.
- Tempo: O((N+M)·D). Medido: 5000 linhas com 20 trocas (D = 40) levam cerca de 1,5 s no total da suíte no `ofs run`.
- Sem genéricos: a API é fixa em `obsidian` (linhas) e `DiffOp`.

## Tipos suportados

`Array<obsidian>` para linhas, `Array<DiffOp>` para operações. Não há tipo de saída além desses.

Licença: Apache 2.0 (`LICENSE`).
