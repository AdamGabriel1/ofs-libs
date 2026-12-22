# ascii85

Codificação Ascii85 da Adobe, usada em PDF e PostScript, e Z85, do ZeroMQ. Quatro bytes viram cinco caracteres.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ascii85}`.

```ofs
attach {F:../lib/ascii85.ofs}

core main() {
    echo(a85_codificar([77, 97, 110, 32], true));        // <~9jqo^~>
    forge r: A85Bytes = a85_decodificar("<~9jqo^~>");
    if (r.ok) { echo(r.bytes[0]); }                       // 77
    echo(z85_codificar([134, 79, 210, 111]));             // Hello
}
```

## API

| Função | O que faz |
|---|---|
| `a85_codificar(b: Array<stone>, moldura: bool = false) -> obsidian` | Codifica em Ascii85 da Adobe, com "z" para quatro zeros. Com `moldura`, envolve em "<~" e "~>". Vazio se algum valor estiver fora de 0..255. |
| `a85_decodificar(s: obsidian) -> A85Bytes` | Decodifica Ascii85 da Adobe. Aceita a moldura "<~ ~>", "z" e espacos em branco. ok=false com caractere ou grupo invalido. |
| `z85_codificar(b: Array<stone>) -> obsidian` | Codifica em Z85. O tamanho precisa ser multiplo de 4 (regra do Z85); senao, ou com valor fora de 0..255, devolve vazio. |
| `z85_decodificar(s: obsidian) -> A85Bytes` | Decodifica Z85. ok=false se o tamanho nao for multiplo de 5 ou houver caractere invalido. |

Tipos:

```ofs
monolith A85Bytes { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Limites

- Não quebra linhas na saída. Não implementa a variante btoa (`y`) nem a RFC 1924.

## Testes

```bash
bash pacotes/ascii85/tests/run.sh
```

## Dependências

Nenhum outro pacote.
