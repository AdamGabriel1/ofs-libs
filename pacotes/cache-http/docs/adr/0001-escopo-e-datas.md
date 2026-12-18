# ADR 0001: escopo do cálculo de validade e conversão de datas

## Status

Aceito.

## Contexto

O pedido pedia `Cache-Control`, `Expires`, `ETag`/`Last-Modified` e cálculo de
validade, com dependência de `datas`. O pacote `datas` do repositório parseia
ISO 8601 — **não** o formato de data do HTTP (IMF-fixdate do RFC 9110 5.6.7).
Sem esse parse, `Expires` não teria como ser lido.

## Decisão

- `chc_para_epoch` implementa a forma fixa IMF-fixdate ("Sun, 06 Nov 1994
  08:49:37 GMT") em parsing por posição, com o calendário conferido pelo
  `datas` (`datas_valida`: bissexto e dias por mês). O dia da semana é
  ignorado (não é conferido) — documentado.
- Época via algoritmo civil de dias (Hinnant), verificado contra
  `email.utils` do Python nos testes (784111777 etc.).
- Validade: `no-cache` → sempre revalidar; `max-age` precede `Expires`;
  no limite idade = vida a resposta já está velha (fresca só se
  vida > idade, RFC 9111 4.2); sem frescor → conservador.
- Armazenabilidade: lista fixa da seção 3 + `no-store` + Authorization sem
  liberação. Outras regras da seção (metodos de request, Warning) ficam fora
  porque o pacote recebe só status e headers.
- Headers como bloco de texto com CRLF/LF — mesma forma que chega do
  `http-cliente` do repositório.

## Consequências

- Sem `Age`/`Date`: idade = agora − recebida_em (quem tem Age ajusta antes).
- `s-maxage` é parseado mas não muda a validade do cache privado — o escopo
  chama só de `max-age` (documentado).
