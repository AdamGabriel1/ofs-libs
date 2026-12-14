# schema

Validação declarativa de estruturas achatadas: tipos, campos obrigatórios e opcionais, listas, com erro que indica o caminho (ex.: `usuario.idade: esperado inteiro`).

- Código: `lib/`. Entrada: `lib/schema.ofs`.
- Testes: `bash pacotes/schema/tests/run.sh`.
- Estado: **fora do registro**. Pacote em rascunho (0.1.0, beta). Não está em `registry.json`, não tem release nem tag; nada aqui foi publicado.
- Licença: Apache 2.0 (`LICENSE`, a adicionar antes de publicar).

## Uso

```
attach {F:lib/schema.ofs}

forge esq: Array<SchemaCampo> = [];
ofs_array_push(esq, schema_campo("usuario.nome", "texto", true));
ofs_array_push(esq, schema_campo("usuario.idade", "inteiro", true));
ofs_array_push(esq, schema_lista("ids", "inteiro", false));

forge chaves: Array<obsidian> = ["usuario.nome", "usuario.idade", "ids.0"];
forge valores: Array<obsidian> = ["Ana", "quarenta", "7"];
forge erros: Array<obsidian> = [];
if (!schema_valida(esq, chaves, valores, erros)) {
    // erros[0] == "usuario.idade: esperado inteiro"
}
```

- `schema_campo(caminho, tipo, obrigatorio) -> SchemaCampo`: campo escalar. `tipo`: `"texto"`, `"inteiro"` ou `"booleano"`.
- `schema_lista(caminho, item, obrigatorio) -> SchemaCampo`: lista de itens escalares, nas chaves `caminho.0`, `caminho.1`, ...
- `schema_valida(esquema, chaves, valores, erros) -> bool`: `chaves` e `valores` são arrays paralelos com caminho pontuado (mesmo formato do `toml_parse`). Acrescenta mensagens `"caminho: mensagem"` em `erros` e devolve `true` só se nenhuma foi acrescentada.

Mensagens: `obrigatorio ausente`, `esperado <tipo>`, `chave repetida`, `campo desconhecido`, `esperado lista`. Item inválido de lista leva o índice: `ids.2: esperado inteiro`.

## Regras

- Validação estrita: chave que não está no esquema é erro.
- `inteiro`: sinal `-` opcional e de 1 a 18 dígitos. `booleano`: exatamente `true` ou `false`.
- Nada é executado nem convertido além do teste de tipo.

## Limites

- Entrada já achatada: a lib não faz parse de JSON. Quem chama transforma o corpo em `chaves`/`valores` (o pacote `json` cuida do parse).
- `texto` aceita qualquer string. Como a entrada é texto, `"12"` passa como `texto`; não há distinção de tipo JSON.
- Sem regex de padrão (fora do MVP).
- Sem objeto nem lista aninhados como tipo: use caminhos pontuados (`usuario.endereco.cep`). Listas são só de escalares.
- Inteiro limitado a 18 dígitos.
- Tamanhos diferentes de `chaves` e `valores` são erro.
