# jwt

JWT HS256: assina e verifica com HMAC-SHA256, exp e comparacao em tempo constante

- Código: `lib/`. Entrada: `lib/jwt.ofs`.
- Testes: `bash pacotes/jwt/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-jwt-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Uso

```
attach {F:lib/jwt.ofs}

forge token: obsidian = jwt_assina("{\"sub\":\"42\",\"exp\":1900000000}", segredo);
if (ofs_str_len(token) == 0) { echo("segredo vazio: nada foi assinado"); }

forge v: JwtRes = jwt_verifica(token, segredo, agora);
if (v.ok) { echo(v.payload); } else { echo("token recusado"); }
```

- `jwt_assina(claims_json, segredo) -> obsidian`: `header.payload.assinatura`; `""` se o segredo for vazio.
- `jwt_verifica(token, segredo, agora) -> JwtRes`: `ok` e `payload` (o JSON do payload).
- `jwt_exp(json) -> stone`: valor de `exp`; `-1` se ausente, `-2` se inválido.

## Regras

- `exp` é opcional: token sem `exp` não expira. Se houver, precisa ser maior que `agora`.
- `exp` inválido (não numérico, negativo, com mais de 18 dígitos) faz o token ser recusado.
- Segredo vazio é erro: `jwt_assina` devolve `""` e `jwt_verifica` rejeita. Um HMAC com chave vazia seria forjável por qualquer um.
- Verificação exige `alg` igual a `HS256`, e a assinatura é comparada em tempo constante.

## Limites

- Só HS256. Sem RS256, ES256 nem `none`.
- Payload em texto ASCII: cada byte >= 128 (caractere UTF-8 não ASCII) vira `?` na leitura. Um nome como `"José"` volta como `"Jos??"`. Use escape JSON (`é`) se precisar do caractere.
- `exp` é lido por busca de texto `"exp":` no payload, sem parser JSON completo.
- Sem `nbf`, `iss` nem `aud`.
- Segredo fraco quebra tudo: use chave de pelo menos 32 bytes aleatórios.
