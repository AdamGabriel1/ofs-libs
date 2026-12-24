# openapi

Gera a descrição OpenAPI 3.1 de uma API a partir das rotas do `ofsweb` e dos esquemas do pacote `schema`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {openapi}`.

```ofs
attach {F:../lib/openapi.ofs}

vein cria(r: Request) -> Response { return ofsweb.json(201, "{\"id\":1}"); }

core main() {
    forge a: App = ofsweb.app();
    ofsweb.post(a, "/clientes", cria);

    forge d: OaDoc = oa_novo("Loja", "1.0.0");
    forge r: OaRota = oa_rota(d, "POST", "/clientes", "Cadastra um cliente");
    oa_corpo(r, [schema_campo("nome", "texto", true)]);
    oa_resposta(r, 201, "Criado", [schema_campo("id", "inteiro", true)]);
    oa_do_app(d, a);        // completa com as rotas ainda nao descritas
    forge texto: obsidian = oa_json(d);
    ofsweb.get(a, "/openapi.json", geode (q: Request) -> Response { return ofsweb.json(200, texto); });
    echo(texto);
}
```

## API

| Função | O que faz |
|---|---|
| `oa_novo(titulo: obsidian, versao: obsidian, servidor: obsidian = "") -> OaDoc` | Documento sem rotas. `versao` e a da sua API; `servidor` e o endereco base, se quiser informar. |
| `oa_rota(d: OaDoc, metodo: obsidian, padrao: obsidian, resumo: obsidian) -> OaRota` | Descreve uma rota, com o mesmo padrao do ofsweb ("/clientes/:id"). Repetir metodo e caminho devolve a rota que ja existe, com o resumo novo. |
| `oa_corpo(r: OaRota, esquema: Array<SchemaCampo>) -> void` | Esquema do corpo JSON que a rota recebe: o mesmo que voce passa a schema_valida. |
| `oa_resposta(r: OaRota, status: stone, descricao: obsidian, esquema: Array<SchemaCampo>) -> void` | Resposta possivel da rota. `esquema` descreve o corpo JSON; lista vazia se nao houver corpo. |
| `oa_do_app(d: OaDoc, a: App) -> stone` | Inclui as rotas do app que ainda nao foram descritas, com o resumo vazio. Rotas por expressao regular ficam de fora: OpenAPI nao as representa. Devolve quantas incluiu. |
| `oa_esquema(campos: Array<SchemaCampo>) -> stone` | JSON Schema (no da stdlib json) de um esquema do pacote schema. "cliente.nome" vira um objeto dentro do outro. |
| `oa_json(d: OaDoc) -> obsidian` | O documento OpenAPI em JSON. Rota sem resposta descrita recebe uma 200 "OK", porque o formato exige ao menos uma. |

Tipos:

```ofs
monolith OaResposta { status: stone  descricao: obsidian  esquema: Array<SchemaCampo> }
monolith OaRota { metodo: obsidian  caminho: obsidian  resumo: obsidian  corpo: Array<SchemaCampo>  respostas: Array<OaResposta> }
monolith OaDoc { titulo: obsidian  versao: obsidian  servidor: obsidian  rotas: Array<OaRota> }
```

## Limites

- Sem parâmetros de query, cabeçalhos, autenticação nem componentes reaproveitados (`$ref`).
- Rotas por expressão regular ficam de fora.
- Cada descrição precisa ser montada antes de chamar `oa_json`.

## Testes

```bash
bash pacotes/openapi/tests/run.sh
```

## Dependências

Pacotes: `ofsweb`, `schema`.
