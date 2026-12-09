# Changelog — tar

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: leitura e escrita de entradas ustar (`ler_entrada`, `escrever_entrada`, `escrever_fim`) sobre buffer de memória.
- Checksum conferido na leitura e calculado na escrita.
- Recusa de caminhos com `..` ou absolutos, na escrita e na leitura.
- Sem gzip nesta versão.
