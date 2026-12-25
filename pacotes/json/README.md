# json

Camada sobre a stdlib `json.ofs`: erros de parse com linha e coluna e leitura de campo com validação de tipo.

- Código: `lib/`. Entrada: `lib/json.ofs`.
- Testes: `bash pacotes/json/tests/run.sh`.
- Estado: beta. Depende da stdlib `json.ofs` (`attach {json}`).

## Diferença para a stdlib

| | stdlib `json` | pacote `jsonx` |
|---|---|---|
| Erro de parse | `json.last_error()`: mensagem com posição em **bytes** | `jsonx.last_error()`: mensagem com **linha e coluna** |
| Coluna | — | em caracteres UTF-8 (acento conta 1), linha começa em 1 |
| Ler campo | `json.get` devolve `-1` se ausente, sem tipo | `ler_texto`, `ler_inteiro`, `ler_bool` validam o tipo e dizem o motivo |
| Namespace | `json` | `jsonx` (para não colidir com a stdlib) |

A stdlib continua disponível e não é alterada. Quem não precisa de linha e coluna pode usar só ela.

## Uso

```
attach {F:lib/json.ofs}

forge raiz: stone = jsonx.parse(texto);
if (raiz < 0) { echo(jsonx.last_error()); }   // "valor invalido na linha 3, coluna 8"

forge idade: JsonInteiro = jsonx.ler_inteiro(raiz, "idade");
if (!idade.ok) { echo(idade.erro); }          // "campo 'idade' esperado inteiro, encontrado texto"
echo(idade.valor);
```

- `jsonx.parse(texto, max_nivel = 256) -> stone`: raiz ou `-1`. Aninhamento acima de `max_nivel` é recusado antes de chegar à stdlib, que lê recursivamente.
- `jsonx.last_error() -> obsidian`: erro do **último `parse`** (não guarda erros de `ler_*`). Vazio se o último `parse` deu certo. Cada `parse` sobrescreve o anterior, então leia logo após a chamada.
- Se a mensagem da stdlib não trouxer posição, `last_error()` devolve a mensagem original, sem linha e coluna inventadas.
- `jsonx.posicao(texto, byte) -> JsonPosicao`: `linha` e `coluna` (1-based) de um byte.
- `jsonx.ler_texto(o, chave) -> JsonTexto`, `ler_inteiro -> JsonInteiro`, `ler_bool -> JsonBool`: campos `ok`, `erro`, `valor`.

## Limites

- Erro de campo não traz linha e coluna: os nós da stdlib não guardam posição. Só o erro de parse tem linha e coluna.
- Inteiro com mais de 18 dígitos vira `decimal` na stdlib, então `ler_inteiro` o recusa.
- Não há leitura opcional (campo ausente é sempre erro) nem leitura de `null` como valor.
- Um BOM UTF-8 no início não entra na contagem de coluna.

Licença: Apache 2.0 (`LICENSE`).
