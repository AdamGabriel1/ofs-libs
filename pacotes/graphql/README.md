# graphql

Lê consultas GraphQL e responde a partir de dados JSON ou de uma função sua, sem declarar esquema.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {graphql}`.

```ofs
attach {F:../lib/graphql.ofs}

// dados em um lugar, calculo em outro: a funcao so trata os campos que precisa
vein campo(obj: stone, nome: obsidian, args: stone) -> stone {
    if (nome == "livro") {
        forge l: stone = json.obj();
        json.put(l, "id", json.clone(json.get(args, "id")));
        json.put(l, "titulo", json.str("Dom Casmurro"));
        return l;
    }
    return -1;    // o resto sai do proprio objeto
}

core main() {
    forge g: Gql = gql_le("query($id: Int!) { livro(id: $id) { titulo } }");
    echo(gql_executa(g, json.obj(), campo, json.parse("{\"id\": 1}")));    // {"data":{"livro":{"titulo":"Dom Casmurro"}}}
}
```

## API

| Função | O que faz |
|---|---|
| `gql_le(consulta: obsidian) -> Gql` | Le uma consulta. Se ok for false, erro e linha dizem o problema. O resultado pode ser guardado e executado varias vezes, enquanto nao houver json.reset(). |
| `gql_padrao(obj: stone, campo: obsidian, args: stone) -> stone` | Funcao de campo que so olha os dados: devolve obj[campo], ou -1 se nao houver. Use como `resolve` quando tudo ja esta no JSON. |
| `gql_executa(g: Gql, raiz: stone, resolve: vein(stone, obsidian, stone) -> stone, variaveis: stone = -1, operacao: obsidian = "", maximo: stone = 10000) -> obsidian` | Executa e devolve a resposta em texto JSON, com "data" e, se houver, "errors". `raiz` e o objeto json de partida. `resolve(obj, campo, args)` devolve o valor do campo como no json, ou -1 para usar obj[campo]; se lancar erro (quake), a mensagem vai para o cliente e o campo fica null. `variaveis` e um objeto json ou -1. `operacao` escolhe pelo nome quando a consulta tem varias. `maximo` limita os campos calculados, contra consultas abusivas. |
| `gql_operacao(g: Gql, operacao: obsidian = "") -> obsidian` | Nome da operacao escolhida: "query" ou "mutation"; "" se nao houver. Confira antes de aceitar uma consulta por GET. |

Tipos:

```ofs
monolith Gql { ok: bool  erro: obsidian  linha: stone  tipo: Array<stone>  nome: Array<obsidian>  apelido: Array<obsidian>  args: Array<stone>  diretivas: Array<stone>  filho: Array<stone>  irmao: Array<stone>  s: obsidian  n: stone  p: stone }
monolith GqlExec { g: Gql  vars: stone  erros: stone  campos: stone  maximo: stone  resolve: vein(stone, obsidian, stone) -> stone }
```

## Limites

- Sem esquema: não há validação de tipos, introspecção nem `subscription`. Ferramentas como o GraphiQL não completam os campos.
- Sem textos com três aspas.
- Um campo por vez, sem agrupar buscas repetidas (N+1).
- Usa os nós do módulo `json`: chame `json.reset()` entre requisições e leia a consulta de novo depois.

## Testes

```bash
bash pacotes/graphql/tests/run.sh
```

## Dependências

Nenhum outro pacote.
