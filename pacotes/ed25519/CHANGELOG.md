# Changelog

## 0.1.0

- Primeira versão: `ed25519_gerar_chaves`, `ed25519_publico_de`,
  `ed25519_assinar` e `ed25519_verificar` sobre OpenSSL (EVP) em runtime.
- Canal beta: o README declara a necessidade de revisão independente e que o
  tempo constante vem do OpenSSL, não deste código.
- Testes em `tests/test_ed25519.ofs` (27 checagens) com os três primeiros
  vetores oficiais do RFC 8032 §7.1 e as rejeições do §5.1.7.
