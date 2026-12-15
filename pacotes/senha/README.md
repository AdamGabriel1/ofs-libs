# senha

PBKDF2-HMAC-SHA256 (RFC 8018) para derivar e verificar senhas.

- Código: `lib/`. Entrada: `lib/senha.ofs`. Depende de `hmac`, `hex` e `codificacao`.
- Testes: `bash pacotes/senha/tests/run.sh`.
- Licença: Apache 2.0.

## Uso

- `senha_deriva(senha, sal, iteracoes, tamanho)`: devolve `tamanho` bytes (`*stone`). Quem chama libera com `ofs_free`.
- `senha_verifica(senha, sal, iteracoes, esperado)`: `esperado` é hex minúsculo com exatamente 64 caracteres (32 bytes); outro tamanho devolve falso. Compara com `hmac_igual_ct`.

`iteracoes >= 1`, `tamanho >= 1` e `sal` não vazio; valores inválidos encerram o programa com erro (`quake`).
O sal aleatório é responsabilidade do chamador (ex.: `random.secure_bytes`).
