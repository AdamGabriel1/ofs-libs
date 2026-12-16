# zip

Leitura de arquivo zip sobre bytes em OFS: lista as entradas e extrai uma, conferindo CRC-32.

- Código: `lib/`. Entrada: `lib/zip.ofs`.
- Testes: `bash pacotes/zip/tests/run.sh`.
- Estado: beta, 0.1.0. Ainda não está no registro (`registry.json`) nem tem release.
- Dependência: `compressao` (`attach {F:../../compressao/lib/compressao.ofs}`; `[deps] compressao = ^0.1.0`). Usa `inflate.descomprimir_cru`, `somas.crc32`, `bytes` e `Saida`.

## Uso

```ofs
attach {F:../lib/zip.ofs}

core main() {
    // p: endereço de n bytes do arquivo .zip (ex.: lido com ofs_alloc)
    forge l: ZipLista = zip_lista(p, n);
    if (l.ok) {
        // l.nomes[i] (obsidian) e l.tamanhos[i] (stone, tamanho descompactado declarado)
    }
    forge s: Saida = zip_extrai(p, n, "pasta/a.txt", 1048576);
    if (s.ok) {
        // s.ptr, s.len: conteúdo conferido com CRC-32
        saida_liberar(s);
    }
}
```

## API

| Função | Descrição |
|---|---|
| `zip_lista(ptr, n) -> ZipLista` | campos `ok`, `erro`, `nomes: Array<obsidian>`, `tamanhos: Array<stone>` |
| `zip_extrai(ptr, n, nome, limite) -> Saida` | primeira entrada com esse nome; `limite` é o máximo de bytes da entrada |

`Saida` vem de `compressao` (`ok`, `erro`, `ptr`, `len`). Quando `ok` é verdadeiro, o buffer é do chamador: libere com `saida_liberar(s)`.

A lista e a extração leem o diretório central (EOCD e cabeçalhos centrais). Um nome perigoso em qualquer entrada recusa o arquivo inteiro, na lista e na extração (fail closed).

## Códigos de erro

| Código | Significado |
|---|---|
| 0 | sem erro |
| 1 | fim do diretório (EOCD) não encontrado: não é zip, ou é menor que 22 bytes |
| 2 | diretório ou cabeçalho inválido ou inconsistente (inclui zip64 e tamanhos que não batem) |
| 3 | nome não encontrado (só em `zip_extrai`) |
| 4 | método não suportado (não é 0 nem 8), ou entrada criptografada (bit 0 do flag) |
| 5 | dados da entrada além do fim do arquivo (truncado) |
| 6 | CRC-32 não confere |
| 7 | caminho perigoso: começa com `/` ou `\`, tem `X:` no início, ou tem segmento `..` (também com `\`), ou nome vazio |
| 8 | tamanho da entrada acima de `limite` |
| 9 | dados DEFLATE inválidos (o código do `inflate` é trocado por 9) |
| 10 | memória insuficiente |
| 14 | argumento inválido: `n < 0`, ou `ptr == 0` com `n > 0` |

## Limitações

- **Só leitura.** Não há escrita de zip, e a biblioteca não grava arquivos: a extração devolve o conteúdo em memória, e o chamador decide onde gravar.
- **Sem zip64, sem multidisco, sem criptografia** (erros 2 e 4).
- **Nomes fora de ASCII imprimível** aparecem com `?` em `zip_lista`, porque o ofs não monta string de byte bruto. A busca em `zip_extrai` compara os bytes crus, então funciona mesmo assim.
- **Limite por chamada.** `limite` vale para uma entrada. Não há limite somado entre várias extrações. O inflate já para em 64 MiB (código 12 do compressao, aqui vira 9).
- **Cabeçalho local:** só o tamanho e o método são lidos do diretório central; o CRC e os tamanhos do cabeçalho local são ignorados.
- **Desempenho:** roda no interpretador `ofs run`. Testes de entrada grande ficam pequenos de propósito.

## Testes

```
bash pacotes/zip/tests/run.sh
```

- `test_lista.ofs`: lista de um zip mínimo, nomes com subpasta, recusa de `..`, `/`, `X:`, arquivo sem EOCD e ponteiro nulo.
- `test_extrai.ofs`: stored, deflate (fluxo fixo de `abc`), entrada vazia, nome ausente, CRC errado, limite exato e acima do limite, e `..` na extração.

Os zips de teste são montados à mão em `tests/ajuda.ofs` (`zip_um`), com um cabeçalho local, o diretório central e o EOCD.

Licença: Apache 2.0 (`LICENSE`).
