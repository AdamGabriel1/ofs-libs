# msgpack

Serialização binária [MessagePack](https://msgpack.org) em OFS: escrita e leitura de nil, bool, inteiros, float64, string, binário, array e map.

- Código e entrada: `lib/msgpack.ofs`.
- Testes: `bash pacotes/msgpack/tests/run.sh`.
- Estado: beta. Sem dependências além de `strbuf` (stdlib).
- Decisão de escopo: `docs/adr/0001-escopo.md`.

## Uso

```
attach {F:lib/msgpack.ofs}

forge b: Array<stone> = [];
msgpack.pack_int(b, -33);
msgpack.pack_str(b, "ola");
msgpack.pack_array(b, 2);
msgpack.pack_bool(b, true);
msgpack.pack_nil(b);

forge r: Leitor = msgpack.leitor(b);
forge x: Item = msgpack.leia(r);        // x.ok, x.tipo == msgpack.INT, x.i == -33
forge s: Item = msgpack.leia(r);        // s.tipo == msgpack.STR, s.s == "ola"
forge a: Item = msgpack.leia(r);        // a.tipo == msgpack.ARR, a.n == 2 (depois, 2 leia)
```

`Array` e `map` são lidos em streaming: `leia` devolve o cabeçalho com `n` e o chamador lê os itens em seguida (`2n` para map).

Erros: `Item.ok == false` e `Leitor.erro == true` (com `Leitor.motivo`). `msgpack.restante(r)` diz quantos bytes faltam ler.

## Limites

- float32 (0xca) na leitura: não aceito, devolve erro. A escrita só produz float64.
- extensões e timestamps: não suportados (erro).
- uint64 acima de 2^63-1 e str com byte 0x00: erro.
- `pack_array`, `pack_map` e `pack_str` recusam tamanhos acima de 2^32-1 (retornam `false`, nada escrito; `pack_str` retorna `bool`).
