# kv-arquivo

Armazenamento chave-valor em um arquivo de log com registros anexados.

- Código: `lib/`. Entrada: `lib/kv_arquivo.ofs`.
- Testes: `bash pacotes/kv-arquivo/tests/run.sh`.
- Estado: novo (beta 0.1.0), ainda não publicado no registro.

## Uso

```ofs
attach {F:caminho/para/kv-arquivo/lib/kv_arquivo.ofs}

forge c: Kv = kv_abrir("dados.kv");
kv_put(c, "nome", "ana");        // bool
forge v: obsidian = kv_get(c, "nome");   // "ana", ou "" se ausente
kv_tem(c, "nome");               // bool
kv_del(c, "nome");               // bool (false se a chave nao existia)
kv_chaves(c);                    // Array<obsidian> com as chaves vivas
kv_compacta(c);                  // bool
```

## Formato

Um registro por linha: `tam(8 hex) SP crc(8 hex) SP corpo LF`. `tam` é o tamanho do corpo em bytes e `crc` é o CRC-32 (0xEDB88320) do corpo. O corpo é `P` + tamanho da chave (8 hex) + chave + valor (put), ou `D` + chave (del). Como o `tam` delimita o corpo, chave e valor podem conter LF.

Ao abrir, um registro com crc errado ou com estrutura inválida é descartado e os demais são mantidos. Um registro cortado no fim (sem o corpo completo) também é descartado. Se algo for descartado, o arquivo é reescrito só com os registros válidos.

`kv_compacta` grava só um registro por chave viva num `.tmp` e troca pelo arquivo com `fs.rename`.

## Regras

- Chave não vazia e sem byte nulo. Valor sem byte nulo (pode ser vazio). Entradas inválidas devolvem `false` e não gravam nada.
- `kv_get` devolve `""` para chave ausente, o mesmo valor de uma chave guardada como `""`. Para distinguir, use `kv_tem`.
- `kv_put` e `kv_del` devolvem `false` se a escrita falhar; nesse caso o estado em memória não muda.

## Limites

- Cada `put` e `del` reescreve o arquivo inteiro (lê, anexa, grava `.tmp` e troca). Custo O(tamanho do arquivo) por operação.
- Busca linear por chave: adequado a centenas de itens.
- Um arquivo com registro inválido no meio só é limpo ao abrir. Se a reescrita de limpeza falhar, o próximo `put` pode anexar após o lixo e perder o novo registro. Não há teste para essa falha de disco.
- A checagem de byte nulo (`kv_texto_ok`) não é testável pela linguagem atualmente: o runtime do OFS encerra a string no NUL e `"\0"` em literal não gera NUL real. A validação está na lib, sem teste.
- CRC-32 bit a bit (sem tabela): simples e suficiente para detectar corrupção acidental, não para integridade contra adulteração.

## Dependências da stdlib (pendente: L1)

Não compila com a stdlib instalada: `stdlib/fs.ofs` só tem `exists`, `size`,
`read`, `write` e `append`. Funções ausentes:

- `lib/kv_arquivo.ofs`: `fs.is_file`, `fs.remove`, `fs.rename`.
- `tests/test_kv_arquivo.ofs`: `fs.temp_dir`, `fs.join`, `fs.remove_all`.

`ofs check pacotes/kv-arquivo/lib/kv_arquivo.ofs` acusa cada uma como
"funcao ... nao existe". Teste que liga quando L1 entrar:
`bash pacotes/kv-arquivo/tests/run.sh`. Hoje a suíte falha no `ofs check`
(erro semântico), não por lógica do pacote.

Licença: Apache 2.0 (`LICENSE`).
