# Changelog

## 0.1.1 — 2026-12-25

- Buffers com segredo são zerados antes de liberar.

## Não lançado

- Zeramento verificado na saída do compilador: o LLVM IR com -O2 e o código de máquina gerado mantêm as escritas de zero antes de cada ofs_free em ed25519_gerar_chaves e ed25519_assinar (checado com ofs ir, opt -O2 e llc -O2). Continua valendo só para buffers crus; a semente em string hex e o array EdChaves.segredo não são zerados.
- ofs_alloc não devolve nulo: em falta de memória o runtime chama exit(1) (ofs/dist/stdlib/runtime/reservoir.ofs). Não há checagem de nulo a fazer.
- Não verificado: tempo constante do caminho inteiro e revisão externa independente (exigida pelo README; não feita).
- Revisão técnica interna (não é a revisão independente exigida pelo README; o canal continua beta).
- Buffers crus com semente e segredo são zerados antes de liberar (`ed_zera`). O array `EdChaves.segredo` não é zerado: o coletor do OFS o libera.
- 13 checagens novas: bytes fora da faixa em segredo, mensagem, assinatura e publico_de; comprimentos 31 e 33 bytes no publico_de; assinatura determinística; bit trocado no início e no fim da assinatura. Total 37.

## 0.1.0

- Primeira versão: `ed25519_gerar_chaves`, `ed25519_publico_de`,
  `ed25519_assinar` e `ed25519_verificar` sobre OpenSSL (EVP) em runtime.
- Canal beta: o README declara a necessidade de revisão independente e que o
  tempo constante vem do OpenSSL, não deste código.
- Testes em `tests/test_ed25519.ofs` (27 checagens) com os três primeiros
  vetores oficiais do RFC 8032 §7.1 e as rejeições do §5.1.7.
