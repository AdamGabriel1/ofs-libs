# totp

Códigos de uso único baseados em tempo (RFC 6238) com HMAC-SHA256, e base32 (RFC 4648).

- Código: `lib/`. Entrada: `lib/totp.ofs`.
- Testes: `bash pacotes/totp/tests/run.sh`.
- Dependências (`[deps]`): `hmac`, `codificacao`.
- Estado: beta, 0.1.0.

## Uso

`totp_b32_codifica(bytes)` e `totp_b32_decodifica(texto)` (devolve `B32Bytes` com `ok` e `bytes`). A decodificação aceita maiúsculas, minúsculas e `=` final.

`totp_codigo(segredo, t)` devolve o código de 6 dígitos do instante `t` (segundos, passo de 30 s). `totp_verifica(segredo, codigo, t)` aceita o passo anterior, o atual e o seguinte.

Segredo vazio ou base32 inválido: `totp_codigo` devolve `""` e `totp_verifica` devolve `false`.

## Limites

- Só HMAC-SHA256 e 6 dígitos.
- A codificação não emite `=` de padding. Não há checagem dos bits finais do base32.
- Não há controle de reuso de código dentro da janela.
- Não é um gerenciador de segredos: guardar o segredo cifrado é responsabilidade de quem usa.

Licença: Apache 2.0 (`LICENSE`).
