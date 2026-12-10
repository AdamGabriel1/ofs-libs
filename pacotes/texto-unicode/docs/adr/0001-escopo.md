# ADR 0001: escopo do texto-unicode

## Contexto

Os pacotes csv e markdown precisam contar caracteres e tratar UTF-8 de forma previsivel. A stdlib tem `utf8` (len, valid, chars, sub, encode, upper/lower), mas sem decodificacao explicita para lista de code points, sem codificacao com validacao de faixa e sem grafemas.

## Verificacao

- Nao existe `texto-unicode` em `pacotes/`. O pacote `slug` remove acentos por tabela fixa de letras latinas do portugues; nao cobre contagem nem validacao, entao nao ha sobreposicao funcional.
- A linguagem tem suporte a UTF-8 na stdlib (`utf8`), mas nao tem tabelas de normalizacao Unicode (NFC/NFD) nem de propriedades de grafema (UAX #29).

## Decisao

Implementar:

1. Validacao UTF-8 estrita (`valido`), reaproveitando `utf8.valid`.
2. Contagem de code points (`contar`) e decodificacao/codificacao, com faixa Unicode checada (0 a 10FFFF, sem surrogates).
3. Grafemas simples (`contar_graferas`): aproximacao por marcas combinantes e ZWJ, sem UAX #29.

Nao implementar normalizacao NFC/NFD: sem tabelas na linguagem, a base seria inventada.

## Consequencias

- Entradas invalidas retornam sentinelas (`-1`, `[]`, `""`) em vez de erro. Quem chama deve checar `valido` quando precisar distinguir.
- Contagem de grafemas diverge de UAX #29 em emoji ZWJ e Hangul. Quem precisar de exatidao deve esperar tabelas na linguagem.
