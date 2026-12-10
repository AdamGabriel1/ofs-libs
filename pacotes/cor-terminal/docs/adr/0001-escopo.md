# ADR 0001: Escopo do cor-terminal

Status: aceita.

## Contexto

A stdlib `terminal_colors` cobre só as 16 cores básicas, sem estilos nem cores de 256. A linguagem OFS não tem `isatty`, então a biblioteca não consegue saber se a saída é um terminal.

## Decisões

1. **O chamador decide o modo.** `cor_ativa(modo: bool)` liga ou desliga a cor. Com modo desligado, toda função devolve texto puro. A biblioteca só gera as sequências.
2. **Sem detecção de TTY.** Quem sabe se a saída é um terminal é o chamador.
3. **Escopo mínimo.** Negrito, sublinhado, reset, cor de texto e fundo na faixa de 256. Sem itálico nem RGB.
4. **Prefixo `cor_`.** Evita colisão com `ansi_*` e `echo_*` da stdlib.
5. **`NO_COLOR` é opcional.** `cor_modo_ambiente()` lê a variável e não altera o modo global.
6. **`getenv` próprio.** `ofs_getenv` do foundation só funciona com o foundation anexado, e o caminho de anexo não é portável. A biblioteca declara o mesmo `getenv` que o foundation usa.

## Consequências

- Sem estado além do modo global, que é um booleano.
- Sequências fora da faixa de cor viram vazio em vez de gerar sequência inválida.
- O chamador que quiser cor em terminal precisa chamar `cor_ativa(true)` explicitamente.
