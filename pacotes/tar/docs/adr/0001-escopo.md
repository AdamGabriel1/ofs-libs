# ADR 0001: Escopo da biblioteca tar

- Status: aceita (versão 0.1.0)
- Data: 2026-12-09
- Pacote: `pacotes/tar/`

## Contexto

O Quarry empacota arquivos, e `compressao` já cobre zlib, gzip e deflate. Falta leitura e escrita do contêiner tar. Não existe `tar` em `pacotes/` nem no registro.

## Decisão

1. Formato ustar (POSIX), cabeçalho de 512 bytes, nomes de até 100 bytes no campo `name`.
2. A API opera sobre memória crua (`stone` com endereço e tamanho), no mesmo estilo de `compressao/lib/bytes.ofs`. Não há leitura de disco: quem chama carrega e grava o buffer.
3. Caminhos com `..` ou absolutos são recusados na escrita e na leitura. Não há extração para o disco nesta versão.
4. Sem gzip. A compressão continua em `compressao`; `tar.gz` é a composição de `compressao` com `tar`, feita pelo chamador.
5. Sem prefixo ustar, sem PAX e sem nomes longos (GNU `@LongLink`). Esses casos devolvem erro explícito.

## Consequências

- A interoperabilidade com GNU tar e Python `tarfile` não foi verificada nesta versão: os testes conferem só a ida e volta da própria biblioteca.
- Quem precisa de nomes maiores que 100 bytes deve esperar uma versão com PAX.
