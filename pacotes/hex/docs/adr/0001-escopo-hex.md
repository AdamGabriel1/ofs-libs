# ADR 0001: escopo do pacote hex

## Status

Aceito.

## Contexto

`docs/IDEIAS-BIBLIOTECAS.md` lista "base64 / hex" como ideia pequena, usada por jwt e hmac. O pacote
`codificacao` já implementa Base64 (RFC 4648) e SHA-1 sobre bytes, então Base64 não deve ser duplicado.

## Decisão

- O pacote `hex` cobre somente base16: `hex_encode` e `hex_decode`.
- `codificacao` não é alterado e não é dependência deste pacote. O acesso a bytes é local, com o mesmo
  padrão `fracture` de `codificacao/lib/cod_bytes.ofs`.
- `hex_encode` gera minúsculas. `hex_decode` aceita minúsculas e maiúsculas.
- Erro de decodificação (tamanho ímpar ou dígito inválido) devolve `-1` e não escreve no destino.
- Sem separadores, prefixo `0x` nem streaming. Esses casos ficam para quem os precisar.

## Consequências

- Jwt e hmac podem usar `hex` sem trazer Base64.
- Quem precisa de Base64 continua usando `codificacao`.
