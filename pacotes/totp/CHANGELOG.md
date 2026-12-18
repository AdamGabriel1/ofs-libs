# Changelog — totp

## Não lançado

- Base32 sai de dentro do pacote: `totp_b32_codifica`/`totp_b32_decodifica` são
  agora fachadas sobre o pacote `base32`. Decodificação ficou estrita com bits
  de descarte não nulos (codificação canônica do RFC 4648) — entradas antes
  aceitas por leniência são recusadas; a saída de qualquer codificador canônico
  continua válida.
- Pendência de publicação: `[deps]` do `ofs.claim` precisa ganhar
  `base32 = ^0.1.0` quando o `base32` estiver no registro (o validador só aceita
  dependência já publicada; a alteração entra junto com a release de `totp`).

## 0.1.0 — 2026-12-15 (beta)

- Primeira versão: base32 (RFC 4648), código TOTP de 6 dígitos com HMAC-SHA256 (RFC 6238) e verificação com janela ±1.
