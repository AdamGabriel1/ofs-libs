# ADR 0001: escopo do pacote diff

Estado: aceito (beta, 0.1.0)

## Contexto

`ofstest` e `docsite` precisam mostrar diferenças entre textos: uma asserção esperada contra a obtida, ou duas versões de uma página. O repositório não tinha biblioteca de diff. Pacotes de referência (heap, lru, semver) usam a mesma estrutura: `lib/`, `tests/run.sh` com `suite_padrao_tests`, `ofs.claim`, README, CHANGELOG e LICENSE.

## Decisão

1. Algoritmo: Myers, greedy com trace. É o padrão de `diff` do Git e produz o menor número de inserções e remoções.
2. Granularidade: linhas (LF). Diff por caractere ou por palavra fica para versões futuras.
3. Saída principal: `Array<DiffOp>` com `tipo` (igual, inserir, remover) e `texto`, na ordem do texto. É a forma que os chamadores podem processar.
4. Saída de apresentação: formato unificado simples, com cabeçalho `---`/`+++`, blocos `@@` e contexto configurável. Não há cores, nem formatos side-by-side, nem diff de diretórios.
5. Tipos fixos: `obsidian` para linhas e `DiffOp`. OFS ainda não tem genéricos, e a API não precisa deles para o caso de uso.
6. Sem dependências.

## Fora de escopo

- Merge de três vias e resolução de conflitos.
- Patch (`apply`) e formato `diff --git` completo.
- Heurísticas de agrupamento semântico (Patience, Histogram).
- Normalização de CR, espaços e encoding.

## Consequências

- O trace do Myers usa memória O(D²). Para diferenças grandes (D na casa de milhares), o uso de memória sobe. O README documenta o limite. Uma versão futura pode trocar por Myers linear em memória, se for necessário.
- O formato unificado não reproduz exatamente o do GNU `diff`: o início de blocos só de inserção não é ajustado. Quem precisar de compatibilidade total deve tratar isso.
