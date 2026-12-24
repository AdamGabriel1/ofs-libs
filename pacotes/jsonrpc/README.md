# jsonrpc

Servidor e cliente JSON-RPC 2.0, com lotes e atendimento por entrada e saída padrão. É a base de protocolos como MCP e LSP.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {jsonrpc}`.

```ofs
attach {F:../lib/jsonrpc.ofs}

core main() {
    forge s: RpcServidor = rpc_novo();
    rpc_metodo(s, "soma", geode (p: stone) -> RpcSaida {
        if (json.len(p) != 2) { return rpc_falha(-32602, "esperava dois numeros"); }
        return rpc_certo(json.int(json.as_int(json.at(p, 0)) + json.as_int(json.at(p, 1))));
    });
    echo(rpc_trata(s, "{\"jsonrpc\":\"2.0\",\"method\":\"soma\",\"params\":[2,3],\"id\":1}"));    // {"jsonrpc":"2.0","id":1,"result":5}
    // servidor de verdade, uma mensagem por linha: rpc_stdio(s);
}
```

## API

| Função | O que faz |
|---|---|
| `rpc_certo(valor: stone) -> RpcSaida` | Resultado de um metodo que deu certo. |
| `rpc_falha(codigo: stone, mensagem: obsidian) -> RpcSaida` | Erro de um metodo. Codigos de -32768 a -32000 sao do protocolo (-32602 = parametros invalidos); use outros para os seus. Zero nao pode (quake). |
| `rpc_novo() -> RpcServidor` | Servidor sem metodos. |
| `rpc_metodo(s: RpcServidor, nome: obsidian, trata: vein(stone) -> RpcSaida) -> void` | Registra um metodo. `trata` recebe o no dos parametros (lista ou objeto), ou -1 se nao vieram. Nome repetido troca o anterior. |
| `rpc_trata(s: RpcServidor, texto: obsidian) -> obsidian` | Trata uma mensagem (um pedido ou um lote) e devolve o texto da resposta. "" quando nao ha o que responder (notificacao). |
| `rpc_pedido(id: stone, metodo: obsidian, params: stone = -1) -> obsidian` | Texto de um pedido. `params` e o no dos parametros, ou -1 para nenhum. |
| `rpc_notificacao(metodo: obsidian, params: stone = -1) -> obsidian` | Texto de uma notificacao, que nao recebe resposta. |
| `rpc_resposta(texto: obsidian) -> RpcResposta` | Le o texto de uma resposta. `id` e -1 se vier nulo ou nao for inteiro. |
| `rpc_enquadra(texto: obsidian) -> obsidian` | Mensagem com o cabecalho Content-Length do LSP. |
| `rpc_stdio(s: RpcServidor, lsp: bool = false, max: stone = 16777216) -> bool` | Atende pela entrada e saida padrao ate a entrada fechar. Com lsp=false, uma mensagem por linha (MCP); com lsp=true, mensagens com Content-Length. Nao use echo no programa: a saida padrao e do protocolo. Os nos json de uma mensagem deixam de valer na seguinte: nao os guarde. Mensagem acima de `max` bytes ou cabecalho invalido encerra e devolve false, porque nao da para saber onde comeca a proxima. |

Tipos:

```ofs
monolith RpcSaida { codigo: stone  mensagem: obsidian  valor: stone }
monolith RpcMetodo { nome: obsidian  trata: vein(stone) -> RpcSaida }
monolith RpcServidor { metodos: Array<RpcMetodo>  ultimo_erro: obsidian }
monolith RpcResposta { ok: bool  codigo: stone  mensagem: obsidian  id: stone  valor: stone }
```

## Limites

- Só a camada JSON-RPC: os métodos do MCP (`initialize`, `tools/list`) ou do LSP ficam por sua conta.
- Atende um pedido por vez.
- `rpc_stdio` esvazia o conjunto de nós da stdlib `json` a cada mensagem: não guarde nós entre chamadas.

## Testes

```bash
bash pacotes/jsonrpc/tests/run.sh
```

## Dependências

Nenhum outro pacote.
