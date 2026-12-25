# hex

Codificação e decodificação hexadecimal (base16) de bytes em memória crua (`*stone`), em OFS puro.
Sem dependências de outros pacotes.

Base64 não faz parte deste pacote: ele já existe em `pacotes/codificacao/`.

## Uso

```ofs
attach {F:caminho/para/hex/lib/hex.ofs}

// Codifica n bytes em minúsculas. Devolve texto com 2 * n caracteres.
forge texto: obsidian = hex_encode(buf, n);      // "ff0010ab"

// Decodifica o texto s em out. Devolve o número de bytes, ou -1 em erro.
// out precisa de pelo menos ofs_str_len(s) / 2 bytes.
forge n: stone = hex_decode("FF0010AB", out);   // 4
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `hex_encode(data, n)` | `*stone`, número de bytes | `obsidian` em minúsculas |
| `hex_decode(s, out, cap)` | `obsidian` hexadecimal, `*stone` de destino, tamanho dele (opcional) | bytes escritos, ou `-1` (inclusive se não couber em `cap`) |
| `hex_val(c)` | código de um caractere | valor 0..15, ou `-1` |
| `hex_get8(base, i)` / `hex_put8(base, i, v)` | ponteiro e índice | byte 0..255 |

`hex_decode` aceita maiúsculas e minúsculas. Devolve `-1` (sem escrever nada) se o comprimento for ímpar
ou se algum caractere não for dígito hexadecimal. Texto vazio decodifica para 0 bytes.

## Testes

```
bash pacotes/hex/tests/run.sh
```

## Limites

- Só codifica e decodifica bytes. Não trata espaços, separadores nem prefixo `0x`.
- Quem chama `hex_decode` aloca o buffer de destino.
- `hex_encode` aceita qualquer byte (recebe `*stone`). `hex_decode` recebe texto `obsidian`, que não pode conter byte `0` porque termina em NUL.

Decisão de escopo: `docs/adr/0001-escopo-hex.md`.
