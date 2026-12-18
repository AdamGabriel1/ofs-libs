# ADR 0001: extração do totp e canonicidade da decodificação

## Status

Aceito.

## Contexto

O `totp` trazia Base32 (RFC 4648) embutido, sem padding e sem checar os bits de
descarte. O pedido era extrair isso num pacote próprio, ajustar o `totp` para
usá-lo e rodar os testes dele.

## Decisão

- API única com padding completo na saída; o `totp` corta os `=` quando quer o
  formato sem padding (comportamento público dele mantido).
- Decodificação aceita padding completo ou nenhum; outra quantidade é erro.
  Motivo: "com e sem padding" do pedido, sem aceitar meias-quantidades ambíguas.
- Bits de descarte não nulos são rejeitados (RFC 4648 seção 3.5, codificação
  canônica). Isso torna o pacote mais estrito que o código antigo do `totp`,
  que não checava — a mudança recusa entradas que não são saída canônica de
  nenhum codificador, e está documentada no CHANGELOG do `totp`.
- A variante "Extended Hex" (base32hex) usa a tabela `0-9A-V` da seção 7, com
  decodificador próprio (não compartilha alfabeto).
- Bytes como `Array<stone>` 0..255, o padrão de `msgpack` e do próprio `totp`.

## Consequências

- `totp` perde as funções internas de base32 e passa a `attach`ar este pacote;
  os testes dele seguem passando (a decodificação canônica não afeta nenhum
  caso coberto).
- Quem dependia da leniência do `totp` para bits sujos precisa limpar a entrada
  (a saída canônica de qualquer codificador sempre passa).
