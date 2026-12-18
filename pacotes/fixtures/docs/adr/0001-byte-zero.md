# ADR 0001: detecção de byte 0 em fixtures binárias

## Status

Aceito.

## Contexto

O pedido cobria "texto, bytes e estrutura". O runtime da linguagem só lê
arquivo como texto: `fs.read` devolve `obsidian`, que termina em NUL — um
byte 0 no meio trunca a leitura silenciosamente.

## Decisão

- `fix_carregar_bytes` compara `fs.size` (bytes reais no disco) com o
  comprimento do texto lido: se o arquivo for maior, há byte 0 e a leitura
  fica `ok=false` com mensagem. Nada silencioso.
- "Estrutura" fica de fora do pacote: parsear JSON/INI é papel dos parsers
  existentes; a fixture entrega o texto bruto.
- Nome relativo com subpasta; `..` e barras dobradas recusados.

## Consequências

- Fixtures binárias precisam não ter byte 0 (documentado no README).
- Se a linguagem ganhar leitura binária, `fix_carregar_bytes` troca o
  mecanismo sem mudar a API.
