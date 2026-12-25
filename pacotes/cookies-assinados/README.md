# cookies-assinados

Cookie `valor.assinatura`, com assinatura HMAC-SHA256 em hex (64 caracteres) sobre o valor. Sem estado no servidor.

- Código: `lib/cookies_assinados.ofs`. Depende de `hmac`.
- Testes: `bash pacotes/cookies-assinados/tests/run.sh`.
- Estado: beta, publicado no Quarry. Não está integrado ao `ofsweb`.

## Uso

- `cookie_assina(valor, chave)`: devolve `valor.assinatura`, ou `""` se o valor tiver caractere fora de `[A-Za-z0-9_.-]` ou se a chave for vazia.
- `cookie_verifica(cookie, chave)`: devolve o valor se a assinatura conferir, senão `""`. Compara em tempo constante.

A chave é parâmetro. De onde ela vem (variável de ambiente, arquivo) é decisão de quem chama. Não coloque chave fixa no código.

O separador é o último ponto, então o valor pode conter ponto. Não há expiração: para validade, grave um timestamp no valor.
