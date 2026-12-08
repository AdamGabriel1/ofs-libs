# Changelog

## Não lançado

- Falta de memória na tabela CRC-32 (criada no primeiro uso) passa a ser tratada: `somas.crc32` devolve 4294967296 e `gzip` devolve erro 13.
