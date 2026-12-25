# mcp

Servidor do Model Context Protocol por entrada e saída padrão. Você registra funções do seu programa, e um assistente de IA que fale MCP passa a poder chamá-las.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Compile com `ofs build` e aponte o binário na configuração de servidores MCP do seu assistente. Em um projeto com o pacote instalado, troque os
`attach` por `attach {mcp}`.

```ofs
attach {F:../lib/mcp.ofs}

core main() {
    forge s: McpServidor = mcp_novo("calculadora", "1.0.0");
    mcp_ferramenta(s, "soma", "Soma dois numeros inteiros",
        "{\"type\":\"object\",\"properties\":{\"a\":{\"type\":\"integer\"},\"b\":{\"type\":\"integer\"}},\"required\":[\"a\",\"b\"]}",
        geode (p: stone) -> McpSaida {
            if (!json.is_num(json.get(p, "a")) || !json.is_num(json.get(p, "b"))) { return mcp_falha("a e b precisam ser numeros"); }
            return mcp_texto("" + (json.as_int(json.get(p, "a")) + json.as_int(json.get(p, "b"))));
        });
    mcp_stdio(s);
}
```

## API

| Função | O que faz |
|---|---|
| `mcp_texto(texto: obsidian) -> McpSaida` | Resposta de uma ferramenta que deu certo. |
| `mcp_falha(texto: obsidian) -> McpSaida` | Resposta de uma ferramenta que falhou. O modelo le o texto e pode corrigir o pedido. |
| `mcp_novo(nome: obsidian, versao: obsidian, instrucoes: obsidian = "") -> McpServidor` | Servidor sem ferramentas. `instrucoes`, opcional, explica ao modelo quando usar o servidor. |
| `mcp_ferramenta(s: McpServidor, nome: obsidian, descricao: obsidian, esquema: obsidian, trata: vein(stone) -> McpSaida) -> void` | Registra uma ferramenta. `esquema` e o JSON Schema dos argumentos, do tipo "object" (quake se nao for). `trata` recebe o no json dos argumentos. Os argumentos vem do modelo e nao sao conferidos contra o esquema: valide dentro de `trata` antes de usar em arquivo, comando ou consulta. |
| `mcp_ultimo_erro(s: McpServidor) -> obsidian` | Falha inesperada mais recente de uma ferramenta, "" se nenhuma. Nao vai para o cliente: registre no seu log. |
| `mcp_trata(s: McpServidor, texto: obsidian) -> obsidian` | Trata uma mensagem e devolve o texto da resposta, ou "" se nao houver o que responder. Para testes ou outro transporte. |
| `mcp_stdio(s: McpServidor) -> bool` | Atende ate o cliente fechar a entrada. Nao use echo no programa: a saida padrao e do protocolo. |

Tipos:

```ofs
monolith McpSaida { texto: obsidian  erro: bool }
monolith McpFerramenta { nome: obsidian  descricao: obsidian  esquema: obsidian  trata: vein(stone) -> McpSaida }
monolith McpServidor { nome: obsidian  versao: obsidian  instrucoes: obsidian  ferramentas: Array<McpFerramenta>  falha: Array<obsidian>  rpc: RpcServidor }
```

## Limites

- Só ferramentas (`tools/list` e `tools/call`), com resposta em texto. Sem recursos, prompts, progresso nem cancelamento.
- Só entrada e saída padrão; sem HTTP.
- Uma chamada por vez: uma ferramenta demorada segura as outras.
- Os argumentos não são conferidos contra o esquema. Eles vêm do modelo: valide antes de usar em arquivo, comando ou consulta.
- Versões do protocolo: 2024-11-05, 2025-03-26, 2025-06-18 e 2025-11-25.
- Testado com um cliente de teste em Python, não com um assistente de verdade.

## Testes

```bash
bash pacotes/mcp/tests/run.sh
```

## Dependências

`jsonrpc`.
