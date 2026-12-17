# ADR 0001: tabelas embutidas, geradas e verificadas contra o unicodedata

## Status

Aceito.

## Contexto

O pedido pedia NFC/NFD/NFKC/NFKD com "tabelas Unicode" e a versão documentada.
As tabelas do UAX #15 não vêm com a linguagem; precisavam de uma fonte.

## Decisão

- Fonte: o módulo `unicodedata` do Python **15.0.0** (registrado no cabeçalho
  do `lib/` e no README). Geração por script (`scripts/gera_normalizacao_*` do
  projeto de quem gera o pacote), gravando:
  - decomposição canônica COMPLETA (recursiva) por code point;
  - decomposição de compatibilidade COMPLETA;
  - ccc ≠ 0;
  - pares compostíveis com **decomposição BRUTA de 2 code points** (não a
  recursiva!) — decomposição crua é o que gera pares intermediários como
  (00EA, 0301) → 1EBF, que a NFC precisa para compor em etapas.
- Tabelas embutidas como literais longos, parseadas para `textmap` UMA vez
  (lazy) na primeira normalização.
- Hangul por algoritmo (UAX #15), sem tabela.
- Testes gerados da mesma fonte: 68 entradas × 4 formas com valores esperados
  literais, mais idempotência — a implementação OFS tem que bater no Python,
  que serve de oráculo de referência.

## Consequências

- A versão do Unicode do pacote é congelada na geração (15.0.0); subir de
  versão regenera as tabelas e o CHANGELOG registra.
- Detalhe verificado na prática: `\xHH` do OFS é BYTE CRU (não codepoint como
  no Python) — o gerador de testes emite `\uXXXX` para não cair nessa
  diferença.
- Pacote grande (~150 KB de tabelas) — aceitável para o catálogo; quem quiser
  leve usa o que precisa e deixa o resto fora.
