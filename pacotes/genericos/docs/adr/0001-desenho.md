# ADR 0001: desenho do pacote genericos

Status: aceito (0.1.0).

## Contexto

A OFS não traz genéricos pronto. O [ADR do paradigma](../../../../docs/adr/0004-paradigma-genericos.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- Só o que falta: `colecoes`, `heap` e `lru` trabalham com tipos fixos. Mapa genérico já existe na biblioteca padrão (`Map<K, V>`) e não foi refeito.
- A ordem e a chave vêm como função, porque a linguagem não tem restrição sobre `T`.
- A fila é um anel, com custo fixo nas duas pontas, e serve também de pilha.
- Vazio volta como `GenOpcao` sem valor; índice fora da faixa é `quake`.

## Consequências

- Não há restrição de tipo ("T precisa ser comparável"): quem chama passa a função de ordem ou de chave.
- No conjunto, itens com a mesma chave em texto contam como iguais.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
