# ADR 0001: funções por família e q em milésimos

## Status

Aceito.

## Contexto

A proposta original tinha `aceita(header, tipo)` e `qualidade(header, valor)`
genéricos. As três famílias de header têm regras de casamento diferentes
confirmei no RFC 9110: Accept usa o range mais específico; Accept-Language usa
o primeiro range na ordem (basic filtering do RFC 4647); Accept-Encoding tem
casamento exato e o caso especial do `identity`.

## Decisão

- Uma família de funções por header (`neg_*`, `neg_*_idioma`,
  `neg_*_codificacao`), com o mesmo trio aceita/qualidade/melhor por família;
  os genéricos cobrem Accept (o caso mais comum).
- `q` em milésimos (`stone` 0..1000) internamente: comparações inteiras,
  sem erro de arredondamento de `crystal`; só `neg_qualidade_*` devolve
  `crystal` (0.0..1.0) para o chamador.
- Entrada malformada (q com letra, fora de 0..1, mais de 3 decimais) vira o
  padrão q=1 naquela entrada — não derruba o header.
- Header vazio = sem header (tudo q=1), documentado no README.

## Consequências

- Chamadores de idioma/codificação usam as funções das famílias deles.
- Sem `Accept-Charset` (obsoleto) — documentado.
