# compressao

> **Status: fora do registro, sem licença definida para redistribuição.**
> O DEFLATE (`lib/deflate.ofs`) foi portado de `core/image.ofs` do projeto MOON, de Samwns
> (https://github.com/Samwns/M.O.O.N). O repositório do MOON não tem arquivo de licença, então
> não podemos publicar este código no Quarry nem sob Apache 2.0 sem autorização do autor.
> Crédito: o código original de DEFLATE é de Samwns (MOON), e a origem de cada parte está no
> comentário de cada arquivo e em `NOTICE`.
> Para liberar: o autor do MOON adiciona uma licença (ou autoriza por escrito) e este pacote entra no registro.

Biblioteca de compressão em OFS (fase 4): DEFLATE cru (RFC 1951), zlib (RFC 1950), gzip (RFC 1952),
Adler-32 e CRC-32. Desenho e decisões em `docs/adr/0001-desenho-compressao.md`.

A biblioteca não depende de `canvas`, `png` nem `zip`. O código de descompressão e de CRC foi copiado
da stdlib (`Obsidian-Fault-Script/ofs/stdlib`), com a origem registrada no comentário de cada arquivo.

## Uso

```ofs
attach {F:../lib/compressao.ofs}

core main() {
    forge p: stone = ...;     // endereço de n bytes (ex.: ofs_alloc)
    forge c: Saida = zlib.comprimir(p, n);
    if (c.ok) {
        forge d: Saida = zlib.descomprimir(c.ptr, c.len);
        // d.ok, d.ptr, d.len: bytes originais
        saida_liberar(d);
    }
    saida_liberar(c);
}
```

Entrada binária é sempre `(ptr: stone, n: stone)`: `ptr` é o endereço de `n` bytes. `n == 0` é entrada
válida, e `ptr` pode ser 0 nesse caso.

## API

Todo resultado é um `Saida` (`lib/saida.ofs`):

| Campo | Significado |
|---|---|
| `ok: bool` | `true` quando `erro == 0` |
| `erro: stone` | código de erro (tabela abaixo); 0 = sem erro |
| `ptr: stone` | endereço do buffer de `ofs_alloc`; 0 quando não há saída |
| `len: stone` | bytes válidos em `ptr` |

Em erro, `ptr` é 0 e nenhum buffer fica alocado. Não há saída parcial. Quando `ok` é verdadeiro, o
buffer é do chamador: libere com `saida_liberar(s)` (seguro chamar duas vezes).

| Função | Descrição |
|---|---|
| `zlib.comprimir(ptr, n) -> Saida` | cabeçalho `78 9c`, DEFLATE fixo, trailer Adler-32 big-endian |
| `zlib.descomprimir(ptr, n) -> Saida` | exige cabeçalho válido, FDICT = 0, Adler-32 conferido, sem sobra |
| `gzip.comprimir(ptr, n) -> Saida` | um membro: `1f 8b 08 00`, MTIME 0, XFL 0, OS 255, trailer CRC-32 e ISIZE little-endian |
| `gzip.descomprimir(ptr, n) -> Saida` | um membro; FEXTRA, FNAME, FCOMMENT e FHCRC são aceitos e pulados (FHCRC não é conferido); CRC-32 e ISIZE conferidos |
| `deflate.comprimir_cru(ptr, n) -> Saida` | DEFLATE cru, sem envelope |
| `inflate.descomprimir_cru(ptr, n) -> Saida` | DEFLATE cru; bytes sobrando depois do fim do stream são erro 11 |
| `somas.adler32(ptr, n, anterior) -> stone` | Adler-32; comece com `anterior = 1`; encadeável |
| `somas.crc32(ptr, n, anterior) -> stone` | CRC-32 (0xEDB88320); comece com `anterior = 0`; mesma convenção de `sha256.crc32_update`. Devolve 4294967296 se faltar memória para a tabela (fora de 32 bits; `gzip` converte em erro 13) |
| `saida_liberar(s: Saida)` | libera o buffer e zera `ptr`/`len` |

Os módulos internos `bytes` (acesso a memória crua, `bytes.ler`/`bytes.escrever` e afins) e `inflate.inflar`
(devolve o `Inflador` com `pos` e o buffer, usado pelos envelopes) são públicos no sentido de OFS, mas
não fazem parte da API estável.

## Códigos de erro (`Saida.erro`)

| Código | Significado |
|---|---|
| 0 | sem erro |
| 1 | cabeçalho zlib inválido: `(CMF*256+FLG) % 31 != 0` |
| 2 | FDICT ativo (dicionário predefinido não suportado) |
| 3 | método ou janela não suportados (`CM != 8` ou `CINFO > 7`) |
| 4 | cabeçalho gzip inválido (`ID1/ID2`, `CM != 8`, bits reservados em FLG) |
| 5 | stream truncado (a entrada acabou antes do fim do bloco, do trailer ou do cabeçalho) |
| 6 | Huffman inválido (tabela incompleta ou sobrescrita fora do caso permitido, símbolo ou comprimento de código inválido, `BTYPE = 3`, distância de código fora da tabela) e bloco stored com NLEN diferente de ~LEN |
| 7 | distância maior que a saída já produzida |
| 8 | Adler-32 do trailer não confere |
| 9 | CRC-32 do trailer não confere |
| 10 | ISIZE (tamanho mod 2^32) não confere |
| 11 | bytes sobrando depois do fim do stream |
| 12 | saída passou de `INFLATE_LIMITE_SAIDA` (64 MiB) |
| 13 | memória insuficiente (`ofs_alloc` devolveu 0) |
| 14 | argumento inválido: `n < 0`, ou `ptr == 0` com `n > 0` |

A ordem de checagem no `zlib.descomprimir` é: cabeçalho (1, 2, 3), decodificação (5, 6, 7, 12, 13),
Adler-32 (8), sobra (11).

## Limitações

- **Só bloco fixo na compressão.** `deflate` emite um único bloco com Huffman fixo e LZ77 com uma
  posição por hash (profundidade 1). A saída é válida, mas maior que a do zlib em entradas grandes.
  Compare conteúdo descomprimido, nunca bytes comprimidos.
- **Descompressão completa:** stored, fixo e dinâmico (RFC 1951).
- **Sem streaming.** A entrada e a saída são um bloco de memória por chamada. O limite de 64 MiB
  (código 12) protege contra bombas de descompressão.
- **Sem nível de compressão.** Não há parâmetro de nível.
- **Sem FDICT** (código 2) e **um membro gzip por chamada**: bytes depois do membro dão erro 11.
- **Sem teste executado para os códigos 12 e 13.** O limite de 64 MiB exigiria descomprimir dezenas de MiB
  no interpretador, e a falta de memória não é provocável nos testes. Os dois caminhos existem no código.
- **Sem I/O.** A biblioteca recebe endereço e tamanho. Quem lê ou grava arquivos é o chamador.
- **Não thread-safe** em um detalhe: a tabela CRC-32 é criada no primeiro uso (estado global de módulo,
  constante depois de criada).
- **Falta de memória:** falhas de `ofs_alloc` viram erro 13 em todos os caminhos, inclusive na tabela
  CRC-32 (criada uma vez no primeiro uso; se a criação falhar, `gzip` devolve 13). O caminho do erro 13
  da tabela não é provocável nos testes, como os códigos 12 e 13 acima.
- **Desempenho:** a biblioteca roda no interpretador `ofs run`. Uma ida e volta de 64 KiB leva alguns
  segundos. Testes de entrada grande ficam pequenos de propósito.

## Testes

```
bash tests/run.sh
```

Cada `tests/test_*.ofs` roda com `ofs run`. A suite passa quando há pelo menos um `PASS`, nenhum `FAIL`
e código de saída 0. `tests/ajuda.ofs` é o auxiliar compartilhado (não é executado sozinho).

- `test_somas.ofs`: vetores de Adler-32 e CRC-32 (incluindo o check value `123456789`), e encadeamento.
- `test_inflate.ofs`: vetores fixo, stored e dinâmico, e um caso para cada código de erro de descompressão
  crua (5, 6, 7, 11, 14). Os vetores de erro foram montados com python3 (bits à mão).
- `test_deflate.ofs`: vazio (`03 00`), ida e volta e entradas com runs.
- `test_zlib.ofs` e `test_gzip.ofs`: vetores do ADR, cada código de erro de cabeçalho, corpo e trailer,
  e membro com FNAME e FEXTRA.
- `test_roundtrip.ofs`: ida e volta nos três envelopes com vazio, 1 byte, 258 bytes, 4096 bytes com
  padrão, NUL no meio e 64 KiB pseudoaleatórios.
- `test_interop.ofs`: `tests/run.sh` gera com `python3 -I` os arquivos de entrada e os comprimidos pelo
  zlib e pelo gzip do python (incluindo um texto de 200 KiB com blocos dinâmicos). A biblioteca descomprime
  esses arquivos e compara com a entrada. Depois grava o que comprimiu, e o `run.sh` confere com
  `zlib`, `gzip` e `zlib.decompressobj(-15)`. Sem `python3`, esse passo é pulado com `SKIP`.
