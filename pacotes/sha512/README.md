# sha512

SHA-512 (FIPS 180-4) em OFS puro, com saída em hex minúsculo.

- Código: `lib/`. Entrada: `lib/sha512.ofs`.
- Testes: `bash pacotes/sha512/tests/run.sh`.
- Estado: beta (0.1.0).

## Uso

```
attach {F:sha512.ofs}
forge h = sha512.str("abc")          // 128 caracteres hex
forge h2 = sha512.bytes(ptr, n)      // ptr = endereço (stone) de n bytes
```

`str` hasha a string caractere a caractere (`ofs_str_char_at & 255`). Para texto com caracteres fora de ASCII, confirme antes que o resultado bate com o hash dos bytes UTF-8 esperados.

## Testes

Vetores do FIPS 180-4 para `""` e `"abc"`, a mensagem de 112 bytes (padding que cruza blocos) e bordas de 111, 112, 127, 128 e 129 bytes (valores conferidos com `sha512sum`). Também há uma checagem de que `>>` em `u64` é lógico.

## Limites

Sem API de arquivo nem streaming: a mensagem inteira precisa estar em memória.

Licença: Apache 2.0 (`LICENSE`).
