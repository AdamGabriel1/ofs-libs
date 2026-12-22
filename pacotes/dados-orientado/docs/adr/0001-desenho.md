# ADR 0001: desenho do pacote dados-orientado

Status: aceito (0.1.0).

## Contexto

A OFS não traz orientação a dados (ECS) pronto. O [ADR do paradigma](../../../../docs/adr/0005-paradigma-dados-orientado.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- Conjunto esparso por componente: os dados ficam lado a lado e tirar um item custa sempre o mesmo.
- O número da entidade leva a geração, então um número antigo não vale para quem reusou a posição.
- Cada coluna é uma variável tipada de quem usa, sem registro central, porque a linguagem não guarda colunas de tipos diferentes num mesmo `Array`.
- `monolith` como componente é gravado por inteiro, com `ecs_poe` ou `ecs_muda`.

## Consequências

- Não há agendador de sistemas: um sistema é um laço ou uma chamada a `ecs_muda`.
- As consultas não têm ordem garantida.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
