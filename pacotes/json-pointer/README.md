# json-pointer

Localiza um valor dentro de um JSON por caminho (RFC 6901) e aplica alterações em lista, o JSON Patch (RFC 6902).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {json_pointer}`.

```ofs
attach {F:../lib/json_pointer.ofs}

core main() {
    forge d: stone = json.parse("{\"cliente\":{\"nome\":\"Ana\",\"fones\":[\"1\",\"2\"]}}");
    echo(json.as_str(jp_pega(d, "/cliente/fones/1")));    // 2
    forge p: stone = json.parse("[{\"op\":\"replace\",\"path\":\"/cliente/nome\",\"value\":\"Bia\"},{\"op\":\"remove\",\"path\":\"/cliente/fones/0\"}]");
    forge r: JpRes = jp_aplica(d, p);
    if (r.ok) { echo(json.stringify(r.doc)); } else { echo(r.erro); }    // {"cliente":{"nome":"Bia","fones":["2"]}}
}
```

## API

| Função | O que faz |
|---|---|
| `jp_divide(p: obsidian) -> JpCaminho` | Separa "/a/b~1c" em ["a", "b/c"]. ok=false se nao comecar com "/" (o vazio aponta o documento todo) ou tiver "~" sem 0 ou 1 depois. |
| `jp_escapa(chave: obsidian) -> obsidian` | Escapa uma chave para usar em um caminho ("~" vira "~0" e "/" vira "~1"). |
| `jp_pega(doc: stone, caminho: obsidian) -> stone` | No apontado pelo caminho, ou -1 se nao existir ou o caminho for invalido. |
| `jp_igual(a: stone, b: stone) -> bool` | Os dois valores sao iguais? A ordem das chaves nao importa, e 1 e igual a 1.0. |
| `jp_aplica(doc: stone, patch: stone) -> JpRes` | Aplica o patch (lista de operacoes add, remove, replace, move, copy e test) em uma copia do documento. Tudo ou nada: em erro `doc` e -1 e o original continua igual. |

Tipos:

```ofs
monolith JpRes { ok: bool  erro: obsidian  doc: stone }
monolith JpCaminho { ok: bool  partes: Array<obsidian> }
```

## Limites

- Não gera o patch a partir de dois documentos e não faz JSON Merge Patch (RFC 7396).
- Se um objeto repetir a mesma chave, vale a primeira.
- Cada alteração em lista a reconstrói: O(n) por operação.

## Testes

```bash
bash pacotes/json-pointer/tests/run.sh
```

## Dependências

Nenhum outro pacote.
