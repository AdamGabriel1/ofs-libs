# Changelog — totp

## 0.1.2 — 2026-12-25

- Passa a usar `hmac`, `codificacao` 1.0.

## 0.1.1 — 2026-12-25

- Depende de `codificacao ^0.2.0`. Com `^0.1.0`, o Quarry acusava conflito ao instalar junto de pacotes que pedem a 0.2.
- `base32` declarado em `[deps]`: o código já usava o pacote, mas o Quarry não o instalava junto.
- O base32 vem do pacote `base32`, com decodificação estrita do RFC 4648.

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
