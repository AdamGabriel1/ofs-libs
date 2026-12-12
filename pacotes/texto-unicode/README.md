# texto-unicode

Validacao UTF-8, contagem de code points e grafemas simples, decodificacao em lista de code points e codificacao de volta. Base para os pacotes csv e markdown.

```ofs
attach {F:../lib/texto_unicode.ofs}   // caminho relativo ao arquivo que importa

texto_unicode.valido("João")            // true
texto_unicode.contar("João")            // 4
texto_unicode.contar_graferas("é") // 1 (grafema; ver limites abaixo)
texto_unicode.decodificar("é")          // [233]
texto_unicode.codificar([233, 97])      // "éa"
```

## Funcoes

| Funcao | Retorno | Invalido |
|---|---|---|
| `valido(s)` | `bool` | - |
| `contar(s)` | `stone`, code points | `-1` |
| `contar_graferas(s)` | `stone`, grafemas simples | `-1` |
| `decodificar(s)` | `Array<stone>` | `[]` (use `valido` para distinguir do texto vazio) |
| `codificar(cps)` | `obsidian` | `""` se algum code point for invalido (surrogates, negativos, acima de U+10FFFF); lista vazia tambem da `""` |

## Limitacoes

- **Sem normalizacao NFC/NFD.** A linguagem OFS nao tem tabelas de normalizacao Unicode. O pacote nao normaliza texto.
- **Grafemas simples, nao UAX #29.** `contar_graferas` descarta apenas as faixas de `_combinante` (e ZWJ). Marcas fora dessas faixas, como U+064E (fatha arabe), contam como grafema proprio. Emoji com ZWJ (familia, profissoes) conta mais de 1; Hangul e pares de indicadores regionais contam por code point.
- A biblioteca `utf8` da stdlib ja oferece `len`, `valid`, `chars`, `sub` e `encode`. Este pacote adiciona a API de decodificacao, codificacao e grafemas com retornos de erro explicitos.

Decisoes em [docs/adr/0001-escopo.md](docs/adr/0001-escopo.md).

## Testes

```
bash pacotes/texto-unicode/tests/run.sh
```
