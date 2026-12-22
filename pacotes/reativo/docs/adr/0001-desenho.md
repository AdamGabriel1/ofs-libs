# ADR 0001: desenho do pacote reativo

Status: aceito (0.1.0).

## Contexto

A OFS não traz reativo pronto. O [ADR do paradigma](../../../../docs/adr/0003-paradigma-reativo.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- Os avisos saem pelo `eventos`: o tópico é o número do nó e o assinante é o número do observador. O valor não vai na mensagem, que só leva texto; a `geode` de entrega lê o valor `T` do nó.
- Desligar só marca o observador, porque `evento_cancela` durante a entrega embaralha a iteração (limite escrito no próprio `eventos`).
- Um derivado só pode depender de nós já criados: a ordem de criação já é a ordem de cálculo e não há ciclo.
- Observadores que mudam fontes sem parar são cortados em 1000 rodadas.

## Consequências

- Todos os valores de um grafo têm o mesmo tipo `T`.
- Não há operadores de fluxo no tempo (debounce, janela, junção assíncrona): só valores e seus derivados.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
