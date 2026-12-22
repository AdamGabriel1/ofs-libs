# ADR 0001: desenho do pacote logica

Status: aceito (0.1.0).

## Contexto

A OFS não traz programação em lógica pronto. O [ADR do paradigma](../../../../docs/adr/0001-paradigma-logica.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- Motor próprio sobre `map`; nenhum pacote do repositório faz unificação.
- Metas e escolhas ficam em pilhas de `Array`, não na recursão: `max_passos` corta consultas sem fim sem estourar a pilha.
- Sem conferência de ocorrência, como no Prolog comum, porque custaria uma varredura do termo a cada ligação. O ciclo é detectado ao mostrar, calcular ou comparar o termo.
- Erro de leitura ou de consulta volta em `erro`; só `logica_vale` lança `quake`, porque devolve `bool`.

## Consequências

- Não há `assert`, operadores próprios, textos, `;` (ou) nem entrada e saída. Escreva o "ou" com duas cláusulas.
- A unificação não confere se uma variável aparece dentro do próprio valor. `X = f(X)` devolve o erro `termo fundo demais` ao mostrar ou calcular o termo.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
