# ADR 0001: representação em bytes e rejeição de zeros à esquerda

## Status

Aceito.

## Contexto

O pedido cobrava IPv4 e IPv6 com parse de CIDR e pertencimento. Endereços
IPv6 precisam de 128 bits — `stone` tem 64, então não cabe inteiro num valor
escalar.

## Decisão

- Endereço parseado vira lista de bytes (`Array<stone>` 4 ou 16) dentro do
  `IprRede`; comparação de prefixo é byte a byte com deslocamento parcial.
- Zero à esquerda em octeto v4 e no prefixo CIDR é rejeitado (a ambiguidade
  octal/hex já vitimou parsers; o `inet_pton` moderno faz igual).
- Normalização v6 pelo RFC 5952 implementada na mão, com a regra do empate:
  comprime a primeira das maiores corridas (verificada contra o Python
  `ipaddress`: `0:0:0:1:0:0:0:1` → `::1:0:0:0:1`).
- IPv4 embutido no fim do v6 é aceito e o resultado sai em grupos hex (a
  forma canônica 5952), sem reconversão para dotted.
- `mesma_rede(a, b, prefixo)` é implementada sobre `contem` com a rede
  construída do endereço normalizado — uma só máquina de comparação de bits.

## Consequências

- Quem quer cálculos de faixa (primeiro/último/broadcast) precisa de outra
  biblioteca ou de uma revisão futura.
- Zone-id não é aceito (documentado no README).
