# llm-cliente

Manda perguntas a modelos de linguagem pela API "chat completions", o formato aceito por vários provedores e por servidores locais como Ollama, vLLM e llama.cpp.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque os
`attach` por `attach {llm_cliente}`.

```ofs
attach {F:../lib/llm_cliente.ofs}

core main() {
    // servidor local do Ollama; para um provedor, use o endereco https:// dele e a chave de uma variavel de ambiente
    forge c: LlmCliente = llm_novo("http://127.0.0.1:11434/v1", "", "llama3.2");
    forge r: LlmResposta = llm_pergunta(c, "Extraia nome e idade: Ana tem 30 anos.", "Responda so com JSON: {\"nome\":texto,\"idade\":numero}");
    if (!r.ok) { quake r.erro; }
    forge j: JsonExtraido = llm_json(r);
    if (j.ok) { echo(json.as_str(json.get(j.raiz, "nome"))); }
}
```

Precisa do OpenSSL 3 do sistema, pelo `https-cliente`: `export OFS_LINK_LIBS="-lssl -lcrypto"` e `OFS_FFI_LIBS="libssl.so.3:libcrypto.so.3"`. Não ponha a chave no código: leia de uma variável de ambiente (pacote `env`).

## API

| Função | O que faz |
|---|---|
| `llm_novo(base: obsidian, chave: obsidian, modelo: obsidian) -> LlmCliente` | Dados do servidor. Ex.: llm_novo("https://api.exemplo/v1", chave, "nome-do-modelo"). `chave` vazia para servidor local sem senha. |
| `llm_msg(papel: obsidian, texto: obsidian) -> LlmMsg` | Monta uma mensagem da conversa. |
| `llm_corpo(c: LlmCliente, msgs: Array<LlmMsg>) -> obsidian` | Texto do pedido em JSON. |
| `llm_le(status: stone, corpo: obsidian) -> LlmResposta` | Le o corpo de uma resposta HTTP do servidor. |
| `llm_conversa(c: LlmCliente, msgs: Array<LlmMsg>) -> LlmResposta` | Manda a conversa e espera a resposta. Nao repete sozinho em erro 429 ou 5xx: use o pacote retry. |
| `llm_pergunta(c: LlmCliente, texto: obsidian, instrucoes: obsidian = "") -> LlmResposta` | Atalho: uma pergunta, com instrucoes opcionais para o modelo. |
| `llm_json(r: LlmResposta) -> JsonExtraido` | Tira o JSON do texto da resposta, mesmo com prosa ou cerca ``` em volta. O modelo pode errar: confira os campos antes de usar. |

Tipos:

```ofs
monolith LlmCliente { base: obsidian  chave: obsidian  modelo: obsidian  prazo_ms: stone  maximo: stone  ca: obsidian }
monolith LlmMsg { papel: obsidian  texto: obsidian }
monolith LlmResposta { ok: bool  erro: obsidian  status: stone  texto: obsidian  fim: obsidian  entrada: stone  saida: stone }
```

## Limites

- A resposta chega inteira: sem streaming, porque o `https-cliente` lê até o fim da conexão.
- Só texto: sem ferramentas, imagens nem parâmetros além do limite de tokens.
- `maximo` vai como `max_tokens`. Alguns modelos só aceitam outro nome para esse campo; deixe 0 neles.
- Sem repetição automática em 429 ou 5xx: combine com o pacote `retry`.
- `http://` só para `127.0.0.1` e `localhost`, para a chave não ir aberta pela rede.
- Testado contra um servidor falso, não contra um provedor de verdade.

## Testes

```bash
bash pacotes/llm-cliente/tests/run.sh
```

## Dependências

`https-cliente`, `json-resposta`.
