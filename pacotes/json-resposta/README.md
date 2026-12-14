# json-resposta

Extrai o primeiro objeto ou array JSON válido de um texto livre, como uma resposta de modelo com cerca ```` ```json ````, prosa antes e depois. Usa o parser do pacote `json` (`jsonx.parse`), não tem parser próprio.

> **Fora do registro.** Este pacote não está em `registry.json` e não tem release publicado. Versão 0.1.0, estado beta.

- Código: `lib/json_resposta.ofs`. Função: `respjson.extrai(texto) -> JsonExtraido`.
- Testes: `bash pacotes/json-resposta/tests/run.sh`.
- Dependência: pacote `json` (`attach {F:../../json/lib/json.ofs}`; `[deps] json = ^0.1.0` no `ofs.claim`).

## Uso

```
attach {F:lib/json_resposta.ofs}

forge r: JsonExtraido = respjson.extrai(resposta_do_modelo);
if (!r.ok) { echo(r.erro); }                  // "nenhum objeto ou array JSON no texto (fim em linha 2, coluna 11)"
forge idade: JsonInteiro = jsonx.ler_inteiro(r.raiz, "idade");
```

`JsonExtraido` tem `ok`, `erro`, `raiz` (handle para `jsonx.ler_*`) e `trecho` (o texto JSON encontrado).

## Regras

- Procura o primeiro `{` ou `[` e acha o fechamento correspondente, respeitando strings e escapes (`"}"` dentro de texto não fecha nada).
- O trecho é validado com `jsonx.parse`. Se for válido, é devolvido.
- **Mais de um objeto:** devolve o primeiro válido. Documentado de propósito: `{"a": 1} e {"b": 2}` devolve `{"a": 1}`.
- Trecho fechado mas inválido é pulado inteiro, e a busca segue depois do fechamento. Nada dentro dele é aproveitado: `{"a": {"b": 1}, x}` não devolve `{"b": 1}`.
- **Nunca adivinha.** Se nenhum trecho é válido, `ok` é falso e `erro` traz a posição.

## Erros

| Situação | Mensagem (`erro`) |
|---|---|
| Sem `{` nem `[` | `nenhum objeto ou array JSON no texto (fim em linha L, coluna C)` |
| Trecho sem fechamento (truncado) | `JSON truncado: nao fecha, iniciado em linha L, coluna C` |
| Nenhum trecho fechado é válido | `nenhum JSON valido; primeiro trecho em linha L, coluna C invalido: <erro do parse> (posicao relativa ao trecho)` |

Linha e coluna são 1-based, e a coluna conta caracteres UTF-8. A posição do erro de parse é relativa ao trecho, não ao texto inteiro.

## Limites

- Um `{` ou `[` sem fechamento na prosa antes do JSON faz o trecho parecer truncado, e a busca para ali. Exemplo: `veja [aqui: {"a": 1}`.
- Só o primeiro trecho é considerado para truncamento. Trechos fechados inválidos são pulados, então um texto com um JSON inválido e depois um válido devolve o válido.
- Não há leitura de `null` nem de campo opcional: isso fica com `jsonx`.
- Não é um parser de JSON com recuperação de erro. Um JSON com vírgula sobrando é erro, não é corrigido.

Licença: Apache 2.0 (o arquivo `LICENSE` ainda não foi copiado para este pacote).
