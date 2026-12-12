# tar

Leitura e escrita de arquivos tar no formato ustar, sobre memória crua (buffer + tamanho). Complementa `compressao` e a empacotagem do Quarry.

- Código: `lib/tar.ofs`. Entrada: `lib/tar.ofs` (`ofs.claim` `main`).
- Testes: `bash pacotes/tar/tests/run.sh`.
- Estado: beta. Sem gzip nesta versão (ver `docs/adr/0001-escopo.md`). Sem dependências.

## Uso

```
attach {F:lib/tar.ofs}

forge cap: stone = 4096;
forge out: stone = tar.alocar(cap);
forge pos: stone = tar.escrever_entrada(out, cap, 0, nome, 5, dados, 3, 48);  // 48 = arquivo, 53 = diretorio
pos = tar.escrever_fim(out, cap, pos);

forge e: TarEntrada = tar.ler_entrada(out, pos, 0);   // e.ok, e.erro, e.nome_pos, e.nome_len, e.dados, e.tamanho, e.prox
```

`ler_entrada` devolve `fim = true` ao encontrar um bloco de zeros. `prox` indica onde começa a próxima entrada.

## Limites

- Nomes têm até 100 bytes e vão só no campo `name`. Prefixo ustar (`prefix`) é recusado com erro 4.
- Caminhos com `..`, ou começando por `/` ou `\`, são recusados: `escrever_entrada` devolve `-1`, `ler_entrada` devolve erro 5.
- Código de erro de `ler_entrada`: 1 truncado, 2 checksum, 3 campo octal, 4 prefixo, 5 caminho perigoso, 6 dados além do fim, 7 typeflag não suportado.
- Typeflag aceitos na leitura: `0` (lido como arquivo), `48` (arquivo) e `53` (diretório). Links, `L` (GNU longlink) e demais tipos devolvem erro 7.
- `escrever_entrada` exige que `dados` tenha `n` bytes legíveis; com `dados` nulo e `n > 0`, ou com `out` nulo, devolve `-1` sem tocar a memória. `escrever_fim` com `out` nulo também devolve `-1`.
- `-1` propaga em cadeia: passar `-1` como `pos` para `escrever_entrada` ou `escrever_fim` devolve `-1` de novo, sem escrever. Verifique cada retorno antes de usar como posição.
- Sem gzip, sem atributos estendidos (PAX), sem links simbólicos tratados.
- A biblioteca não lê nem grava arquivos no disco: o chamador carrega o buffer.
