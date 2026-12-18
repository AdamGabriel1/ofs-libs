# binario

Leitura e escrita de inteiros e bytes em buffers crus (`*stone`), com endianness
(big/little), offset e verificação de limites. Em OFS puro, sem dependências.

Feito para ser a base de outros pacotes que montam ou desmontam formatos binários
(cabeçalhos de protocolo, somas de verificação, PDF), sempre com a mesma regra:
fora dos limites ou valor fora da faixa, nada é escrito e o erro volta explícito.

## Representação de bytes na OFS

`stone` é inteiro com sinal de 64 bits; `u8`/`u16`/`u32` são sem sinal de verdade
(conferido no código-fonte da linguagem: `docs/LANGUAGE_REFERENCE.md`, seção 2).
Um u32 é lido com máscara `0xFFFFFFFF` e gravado recusando valores acima de
4294967295, então não há perda nem ambiguidade de sinal. O acesso ao byte usa
ponteiro `*u8` dentro de `fracture`, o mesmo padrão de `hex` e `codificacao`.

## Uso

```ofs
attach {F:caminho/para/binario/lib/binario.ofs}

forge buf: *stone = ofs_alloc(8) as *stone;

bin_escrever_u32_be(buf, 8, 0, 0xDEADBEEF);
bin_escrever_u16_le(buf, 8, 4, 7);

forge v: stone = bin_ler_u32_be(buf, 8, 0);        // 3735928559
forge bloco: BinBytes = bin_ler_bytes(buf, 8, 0, 4); // { ok, bytes: [222,173,190,239] }

ofs_free(buf);
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `bin_get8(buf, cap, off)` | buffer, capacidade, offset | byte 0..255, ou `-1` fora dos limites |
| `bin_put8(buf, cap, off, v)` | buffer, capacidade, offset, byte | `bool` |
| `bin_ler_u16_be` / `bin_ler_u16_le` | buffer, capacidade, offset | 0..65535, ou `-1` |
| `bin_escrever_u16_be` / `bin_escrever_u16_le` | idem + valor 0..65535 | `bool` |
| `bin_ler_u32_be` / `bin_ler_u32_le` | buffer, capacidade, offset | 0..4294967295, ou `-1` |
| `bin_escrever_u32_be` / `bin_escrever_u32_le` | idem + valor 0..4294967295 | `bool` |
| `bin_ler_bytes(buf, cap, off, n)` | buffer, capacidade, offset, quantidade | `BinBytes { ok, bytes }` |
| `bin_escrever_bytes(buf, cap, off, dados)` | buffer + `Array<stone>` 0..255 | `bool` |

`cap` é a capacidade do buffer em bytes, informada por quem chama. `off` negativo,
`off + tamanho > cap` ou valor fora da faixa do tipo: leitura devolve `-1` (ou
`ok = false`), escrita devolve `false` e não escreve nada — nem parcialmente.

## Testes

```
bash pacotes/binario/tests/run.sh
```

64 checagens: ida e volta de u16/u32 nos dois endianness, espalhamento de bytes
(0x1234, 0x01020304), valores de borda (0, 65535, 0x80000000, 0xFFFFFFFF), limites
(offset no fim, negativo, cap menor), recusa de valor fora da faixa sem sujar o
buffer, blocos de bytes e leitura em partes.

## O que não faz

- Não implementa formatos de arquivo, compressão nem checksums (isso é papel dos
  pacotes que usam este).
- Não lê u64/i64 nem floats: só o que está na API acima.
- Não aloca nem libera buffers: quem chama é dono da memória (`ofs_alloc`/`ofs_free`).
- Não segue ponteiros nem faz aritmética além de offset + tamanho.
- Não detecta buffer de `cap` mentiroso (maior que a memória real) — `cap` é
  confiança do chamador, como todo acesso crua na OFS.

## Dependências

Nenhuma. Só o runtime embutido (`ofs_array_push`/`ofs_array_get`/`ofs_array_len`).

Decisão de escopo e de representação: `docs/adr/0001-escopo-e-representacao.md`.
