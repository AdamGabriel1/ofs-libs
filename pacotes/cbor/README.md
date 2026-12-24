# cbor

Lê e escreve CBOR (RFC 8949), o formato binário usado em WebAuthn, COSE e IoT.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {cbor}`.

```ofs
attach {F:../lib/cbor.ofs}

core main() {
    forge b: Array<stone> = [];
    cbor_mapa(b, 1);
    cbor_texto(b, "temp");
    cbor_decimal(b, 21.5);
    echo(ofs_array_len(b));          // 15

    forge l: CborLeitor = cbor_leitor(b);
    forge m: CborItem = cbor_le(l);
    forge chave: CborItem = cbor_le(l);
    forge valor: CborItem = cbor_le(l);
    if (!valor.ok || m.tipo != CBOR_MAPA) { echo(valor.erro); return; }
    echo(chave.s + " = " + valor.f);    // temp = 21.5
}
```

## API

| Função | O que faz |
|---|---|
| `cbor_inteiro(b: Array<stone>, v: stone) -> void` | Inteiro. |
| `cbor_texto(b: Array<stone>, s: obsidian) -> void` | Texto. Deve ser UTF-8 valido, como o formato exige; se nao for, quake. |
| `cbor_bytes(b: Array<stone>, d: Array<stone>) -> void` | Bytes crus. Valor fora de 0..255 e quake. |
| `cbor_lista(b: Array<stone>, n: stone) -> void` | Cabecalho de lista com `n` itens; escreva os n itens em seguida. |
| `cbor_mapa(b: Array<stone>, n: stone) -> void` | Cabecalho de mapa com `n` pares; escreva chave, valor, chave, valor... em seguida. |
| `cbor_etiqueta(b: Array<stone>, n: stone) -> void` | Etiqueta (ex.: 1 = data em segundos), seguida do item etiquetado. |
| `cbor_bool(b: Array<stone>, v: bool) -> void` | Verdadeiro ou falso. |
| `cbor_nulo(b: Array<stone>) -> void` | Nulo. |
| `cbor_decimal(b: Array<stone>, v: crystal) -> void` | Numero com casas decimais, sempre em 64 bits. |
| `cbor_leitor(bytes: Array<stone>) -> CborLeitor` | Leitor no comeco dos bytes. |
| `cbor_fim(l: CborLeitor) -> bool` | Acabaram os bytes? |
| `cbor_le(l: CborLeitor) -> CborItem` | Le o proximo item. Em lista e mapa, `n` diz quantos itens ou pares vem depois. Em erro, ok=false e o leitor vai para o fim. |
| `cbor_pula(l: CborLeitor, nivel: stone = 0) -> bool` | Pula o proximo item inteiro, com tudo o que houver dentro. false se houver erro ou mais de 100 niveis. |

Tipos:

```ofs
monolith CborLeitor { buf: Array<stone>  pos: stone }
monolith CborItem { ok: bool  erro: obsidian  tipo: stone  i: stone  f: crystal  s: obsidian  bytes: Array<stone>  n: stone }
```

## Limites

- Inteiros fora de -2^63 a 2^63-1 e texto com byte zero são recusados.
- A escrita usa o menor cabeçalho, mas decimais saem sempre em 64 bits e as chaves de mapa não são ordenadas: não é a forma determinística da RFC.

## Testes

```bash
bash pacotes/cbor/tests/run.sh
```

## Dependências

Nenhum outro pacote.
