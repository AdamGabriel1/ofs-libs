# form-urlencoded

Codificação e decodificação de `application/x-www-form-urlencoded` (WHATWG URL
Standard), com chaves repetidas, espaço como `+` e `%XX` em qualquer caixa.
Bytes ≥ 128 (UTF-8) são aceitos na ida e na volta.

Depende de `url` (ofs-libs) — os helpers de dígito hex (`url_hex`, `url_hexdig`).

## Uso

```ofs
attach {F:caminho/para/form-urlencoded/lib/form_urlencoded.ofs}

// serializar: arrays paralelos de chaves e valores
forge corpo: obsidian = fu_codificar(["nome", "tags"], ["João", "a b"]);

// parse: as listas vinham vazias e saem preenchidas
forge ch: Array<obsidian> = [];
forge va: Array<obsidian> = [];
if (fu_decodificar(corpo, ch, va)) {
    echo(fu_obter(ch, va, "nome"));                    // "João"
    forge vals: Array<obsidian> = fu_obter_todos(ch, va, "cor");   // repetidos
}
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `fu_codificar(chaves, valores)` | arrays paralelos | texto urlencoded |
| `fu_decodificar(texto, chaves, valores)` | texto + listas a preencher | `bool` |
| `fu_obter(chaves, valores, chave)` | listas + chave | primeiro valor, ou `""` |
| `fu_obter_todos(chaves, valores, chave)` | listas + chave | `Array<obsidian>` |

- Chaves repetidas viram entradas repetidas na serialização e continuam
  repetidas no parse (o `fu_obter_todos` devolve todas, na ordem).
- `fu_obter` devolve a **primeira** ocorrência; ausente devolve `""`
  (chave com valor vazio também devolve `""` — use `fu_obter_todos`/o parse
  para distinguir).

## Regras (WHATWG urlencoded parser/serializer)

- Parse: `+` vira espaço; `%XX` com hex válido vira byte; hex inválido ou
  truncado, `%00`, controles crus (0x00–0x1F, 0x7F) e bytes crus ≥ 128 são
  **erro** (tudo tem de vir percent-encodeado); `&` separa pares; o primeiro
  `=` do par separa nome e valor; par sem `=` tem valor vazio; par vazio
  (entre dois `&&`) é pulado.
- Serialização: `*`, `-`, `.`, alfanumérico e `_` ficam crus; espaço vira `+`;
  o resto sai como `%XX` em maiúsculas (UTF-8 byte a byte).

## Testes

```
bash pacotes/form-urlencoded/tests/run.sh
```

39 checagens: exemplos do WHATWG (`+`, `%20`, `%2B`, hex minúsculo, `%61…`),
chaves repetidas (2 e 3 ocorrências), UTF-8 (`é`, `中`), erros (`%zz`, truncado,
`%00`, controle cru, byte cru ≥ 128), serialização de cada classe de byte,
`obter`/`obter_todos` e ida e volta de 8 entradas com UTF-8 e escapes.

## O que não faz

- Não processa HTML nem `multipart/form-data` (o `multipart` já existe no
  repositório).
- Não faz conversão de conjunto de caracteres: o texto já é UTF-8; `%XX`
  decodifica bytes e o resultado é interpretado como vier (malformado também
  passa, como o WHATWG faz).
- Sem limite de tamanho: o chamador controla o tamanho da entrada.
- Sem ordenação canônica de chaves (a ordem de entrada é preservada).

## Dependências

- `url` ^0.1.0 (ofs-libs) — `url_hex` (valor de dígito hex) e `url_hexdig`
  (dígito hex de saída). O decodificador do `url` 0.1.1 é ASCII-estrito;
  este pacote aceita `%XX` com bytes ≥ 128 montando o texto resultante byte a
  byte (verificado no runtime — ver `docs/adr/0001-bytes-altos.md`).

## Referência

WHATWG URL Standard — `application/x-www-form-urlencoded` (parser e serializer).
