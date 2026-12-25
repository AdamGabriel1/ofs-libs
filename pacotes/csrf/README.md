# csrf

Token CSRF para formulários, sem estado no servidor. Token = `valor.assinatura`: `valor` são 32 bytes aleatórios em hex, `assinatura` é HMAC-SHA256 hex (64 caracteres) sobre `ofs-csrf-v1|sessao|valor`.

- Código: `lib/csrf.ofs`. Depende de `hmac` (`[deps]`). O valor aleatório vem de `random.secure_bytes` da stdlib.
- Testes: `bash pacotes/csrf/tests/run.sh`.
- Estado: beta, publicado no Quarry.

## Uso

- `csrf_gera(sessao, chave)`: devolve o token para a sessao, ou `""` se a sessao estiver vazia ou a chave tiver menos de 32 bytes.
- `csrf_verifica(token, sessao, chave)`: `true` se o token foi gerado para essa sessao com essa chave. Vazio, formato errado, outra sessão ou valor adulterado dão `false`. Compara em tempo constante.

A sessão é identificador que quem chama informa (id da sessão ou do usuário). A chave é parâmetro: de onde ela vem (variável de ambiente, arquivo) é decisão de quem chama. Não coloque chave fixa no código.

Não há expiração nem token por formulário. Para validade, grave um timestamp na sessão e confira.
