# ADR 0001: bytes altos no form-urlencoded

## Status

Aceito.

## Contexto

O pedido pedia dependência do `url`, cuidado com espaço como `+`, `%XX` e
chaves repetidas. O `url` 0.1.1 recusa decodificar `%XX` com byte ≥ 128 (README
dele: "subir quando obsidian aceitar bytes brutos"). Formulários com nome
`João` chegam como `nome=Jo%C3%A3o` — recusar isso deixaria o pacote inútil
para o caso mais comum.

Verificação no runtime (teste reproduzível): `ofs_str_substr("é", 0, 1)`
devolve o byte 0xC3 sozinho; concatenação e `ofs_str_len` o contam por byte;
`"C3"+"A9"+"a"` concatena igual a `"éa"` (comparação `==` devolve true).
Ou seja: obsidian carrega bytes crus ≥ 128 — a limitação do `url` é uma
decisão de estrita ASCII, não um limite do runtime.

## Decisão

- O decodificador deste pacote aceita `%XX` com qualquer byte ≥ 0x20 e ≤ 0xFF
  (montando o texto byte a byte); recusa `%00`, controles e bytes crus não
  encodeados.
- A montagem byte a byte usa uma tabela constante de bytes 0x80–0xFF.
- A dependência declarada é `url`, usada nos helpers de dígito hex
  (`url_hex`/`url_hexdig`) — evita duplicar o vocabulário e mantém a mesma
  família de escape.
- Serializador próprio conforme o WHATWG ( `*-.` alfanumérico `_` crus,
  espaço `+`, resto `%XX` maiúsculo).

## Consequências

- Divergência documentada frente ao `url` 0.1.1; quando o `url` subir para
  bytes brutos, o `fu_dec_componente` pode virar chamada direta.
- Sem normalização de formulário (sem charset conversion): o WHATWG não
  exige e nem é papel do pacote.
