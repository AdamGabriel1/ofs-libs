# base32

Codificação e decodificação Base32 (RFC 4648) e a variante "Extended Hex"
(base32hex, seção 7), com padding na saída e decodificação com ou sem padding.
Em OFS puro, sem dependências.

O `totp` já embutia Base32 internamente: agora ele usa este pacote (ver o
CHANGELOG dele).

## Uso

```ofs
attach {F:caminho/para/base32/lib/base32.ofs}

forge b: Array<stone> = [102, 111, 111, 98, 97, 114];     // "foobar"
forge t: obsidian = b32_codificar(b);                       // "MZXW6YTBOI======"

forge r: B32Bytes = b32_decodificar(t);
if (r.ok) { /* r.bytes */ }

forge hex: obsidian = b32_codificar_hex(b);                 // "CPNMUOJ1E8======"
if (b32_validar("MZXW6YQ=")) { /* ... */ }
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `b32_codificar(bytes)` | `Array<stone>` 0..255 | texto com padding |
| `b32_decodificar(texto)` | texto Base32 (com/sem padding) | `B32Bytes { ok, bytes }` |
| `b32_codificar_hex(bytes)` | `Array<stone>` 0..255 | base32hex com padding |
| `b32_decodificar_hex(texto)` | texto base32hex | `B32Bytes { ok, bytes }` |
| `b32_validar(texto)` | texto Base32 | `bool` |

Bytes entram e saem como `Array<stone>` com valores 0..255 (a convenção do
repositório para listas de bytes).

## Regras da decodificação

- Maiúsculas e minúsculas são aceitas.
- Padding `=` é opcional na entrada: sem padding ou com o padding completo
  (`(8 - resto) % 8`); outra quantidade é erro.
- Comprimento impossível (resto 1, 3 ou 6 módulo 8), `=` no meio e caractere fora
  do alfabeto são erro.
- **Codificação canônica** (RFC 4648 seção 3.5): bits de descarte do fim
  não nulos são erro. Ex.: `MZXW6YR` é recusado porque os 3 bits descartados
  não são zero.

## Testes

```
bash pacotes/base32/tests/run.sh
```

51 checagens, incluindo os **vetores oficiais da RFC 4648 seção 10** para
Base32 e base32hex, ida e volta, maiúsculas/minúsculas, padding, tamanhos
impossíveis e bits de descarte.

## O que não faz

- Não emite sem padding (`b32_codificar` sempre completa com `=`; quem quer sem
  padding corta os `=` do fim — é o que o `totp` faz).
- Não aceita Crockford, z-base-32 nem outras variantes fora do RFC 4648.
- Não faz streaming nem quebra de linha (sem MIME wrap).
- Entrada é `Array<stone>`, não buffer crua nem texto com NUL.

## Dependências

Nenhuma.

Decisões: `docs/adr/0001-extracao-do-totp-e-canonicidade.md`.
