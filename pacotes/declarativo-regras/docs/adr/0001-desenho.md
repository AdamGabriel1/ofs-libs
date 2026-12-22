# ADR 0001: desenho do pacote declarativo-regras

Status: aceito (0.1.0).

## Contexto

A OFS não traz regras declarativas pronto. O [ADR do paradigma](../../../../docs/adr/0006-paradigma-declarativo-regras.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- As regras são texto, para ficarem fora do código; a avaliação é uma árvore interpretada, sem executar OFS.
- O `schema` confere os fatos antes da aplicação, numa função separada (`regras_confere`), porque nem todo uso tem esquema.
- O `schema` só vê texto. O valor de texto vai com uma aspa na frente, para que `"12"` não passe por inteiro.
- Ordem fixa: prioridade maior primeiro e, no empate, a ordem do arquivo. A trilha explica cada mudança.

## Consequências

- Cada regra age no máximo uma vez por aplicação: não há laços.
- Um texto entre aspas não aceita aspas dentro.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
