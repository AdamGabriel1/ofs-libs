# tokens

**Fora do registro.** Este pacote nao esta em `registry.json` e nao tem release publicado.

Estimativa aproximada da quantidade de tokens de um texto e truncamento para caber num limite de contexto.

**Aviso: a estimativa e aproximada e NAO e o tokenizador real de nenhum modelo.** Modelos usam vocabularios proprios (BPE, SentencePiece etc.), e a contagem real pode diferir bastante, principalmente para codigo, numeros, idiomas fora do ingles e emoji. Para orcamento exato de contexto, use o tokenizador do modelo.

## Regra usada

`tokens = ceil(code_points / 4)`. Conta-se por code point (via `texto-unicode`), nao por byte: `"ação"` tem 4 code points e 6 bytes, logo 1 token. Texto vazio tem 0 tokens.

Escolha: a regra de 4 caracteres por token e a aproximacao mais simples e conhecida para ingles; nao reflete o custo real de outros idiomas.

## Uso

```ofs
attach {F:tokens/lib/tokens.ofs}   // caminho relativo ao arquivo que importa

tokens.estimar("abcde")          // 2
tokens.estimar("ação")           // 1
tokens.truncar("ação€😀", 1)     // "ação"  (4 code points, sem cortar no meio)
tokens.truncar("oi", 10)         // "oi"    (limite maior que o texto)
```

## Funcoes

| Funcao | Retorno | Invalido |
|---|---|---|
| `estimar(s)` | `stone`, tokens aproximados | `-1` se `s` nao for UTF-8 valido |
| `truncar(s, limite)` | `obsidian`, prefixo com no maximo `limite * 4` code points | `""` se `limite <= 0` ou `s` nao for UTF-8 valido |

`truncar` devolve o texto original se ele ja couber. Corta sempre na fronteira de code point, e o resultado satisfaz `estimar(truncar(s, n)) <= n`.

## Dependencias

- `pacotes/texto-unicode` (`contar`, `valido`, `decodificar`, `codificar`), referenciado por caminho relativo: `attach {F:../../texto-unicode/lib/texto_unicode.ofs}`. Ao publicar, esse caminho precisa existir junto do pacote.

## Limitacoes

- Estimativa fixa de 4 code points por token; nao e calibrada para nenhum modelo.
- Sem contagem por palavras nem por grafema.

## Testes

```
bash pacotes/tokens/tests/run.sh
```
