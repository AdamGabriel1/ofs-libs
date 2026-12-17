# normalizacao-unicode

Formas de normalização Unicode **NFC, NFD, NFKC e NFKD** (UAX #15).
Tabelas embutidas, geradas a partir do `unicodedata` do Python — **Unicode
15.0.0** (a versão exata está registrada no cabeçalho do `lib/` e os testes
conferem cada valor de volta contra a mesma fonte).

Depende de `texto-unicode` (decodificar/codificar code points UTF-8).

## Uso

```ofs
attach {F:caminho/para/normalizacao-unicode/lib/normalizacao_unicode.ofs}

forge nfc: obsidian  = nu_nfc("A\u030A");      // "Å"
forge nfd: obsidian  = nu_nfd("Å");            // "A\u030A"
forge nfkd: obsidian = nu_nfkd("ﬁ");           // "fi"
forge nfkc: obsidian = nu_nfkc("Ω");           // "Ω"

if (!nu_esta_normalizado(texto, "nfc")) { texto = nu_nfc(texto); }
```

## API

| Função | Efeito |
|---|---|
| `nu_nfc(texto)` | composição canônica |
| `nu_nfd(texto)` | decomposição canônica + ordenação canônica |
| `nu_nfkc(texto)` | decomposição de compatibilidade + composição |
| `nu_nfkd(texto)` | decomposição de compatibilidade |
| `nu_esta_normalizado(texto, forma)` | `nfc`/`nfd`/`nfkc`/`nfkd`; outra devolve `false` |

## Como está implementado

- Tabelas embutidas (lazy, parseadas uma vez por processo): decomposição
  canônica completa (2 061 entradas), decomposição de compatibilidade completa
  (5 857, já cobre as canônicas), classes de combinação ≠ 0 (922) e pares
  compostíveis primários (941 — pares de DECOMPOSIÇÃO BRUTA, o detalhe que
  faz NFC compor `e + ^ + ´` em duas etapas).
- Hangul algorítmico (UAX #15): silabas abrem em jamo e `L+V`/`LV+T` compõem
  sem tabela.
- Ordenação canônica por inserção estável dentro da corrida de não-bases.
- Composição canônica do UAX #15 com a regra de bloqueio (ccc intermediário ≥
  ccc do candidato).
- Sem `stream-safe` (o texto de entrada é assumido já válido em UTF-8 —
  `texto_unicode.decodificar` recusa inválidos com lista vazia).

## Testes

```
bash pacotes/normalizacao-unicode/tests/run.sh
```

30 checagens que cobrem **68 entradas × 4 formas** conferidas contra o
`unicodedata` do Python: exemplos do UAX #15 (A+ring, `ẛ̣`, `q ̣̇`, grego
dialytika tonos), Hangul (LV, LVT, round trip), ligaduras, compatibilidade
(`Ω`, `½`, fullwidth), Tibeto/Bengali/Hebraico (casos de composição
bloqueada), 60 strings aleatórias com semente fixa, idempotência das quatro
formas e `esta_normalizado` (incluindo forma inválida → false).

## O que não faz

- Não traduz, não remove acentos (para acentuação tem o `slug`/`utf8` da
  stdlib — sem acento é outra conversa).
- Não faz `NFC_subset`/`NFC_QC` rápido (roda a normalização inteira).
- Sem normalização de identificador (NFKC_casefold) nem maiúsculas/minúsculas.
- Entrada precisa ser UTF-8 válido (texto-unicode já recusa inválidos).
- Não detecta ou corrige texto marcado como "stream unsafe" (sequências com
  mais de 30 marcas combinantes).

## Dependências

- `texto-unicode` ^0.1.0 — decodificar o texto em code points e codificar o
  resultado de volta: é exatamente a fronteira UTF-8 ↔ code points que a
  normalização precisa.
- stdlib `textmap` (tabelas) — não conta como dependência de registro.

Tabelas geradas por script (unicodedata 15.0.0 do Python); ver
`docs/adr/0001-tabelas.md`.
