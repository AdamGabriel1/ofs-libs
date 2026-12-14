# sse

Leitura e escrita de frames Server-Sent Events (texto puro, zero dependencias)

- Código: `lib/`. Entrada: `lib/sse.ofs`.
- Testes: `bash pacotes/sse/tests/run.sh`.
- Estado: **fora do registro** (não publicado no Quarry; sem release). Versão 0.1.0, canal beta.
- Licença: Apache-2.0 (declarada em `ofs.claim`; arquivo `LICENSE` ainda não copiado).

## Funções

| Função | Devolve |
| --- | --- |
| `sse_parse(texto, tipos, dados, ids, retries)` | quantidade de eventos emitidos; preenche os quatro arrays paralelos |
| `sse_formata(tipo, dado, id, retry)` | um frame pronto para envio (termina em linha em branco), ou `""` se a entrada for inválida |

## Regras

- Evento só é emitido ao achar linha em branco depois de campos. Bloco truncado no meio do evento não gera evento.
- Sem `event:` o tipo é `message`. Várias linhas `data:` são juntadas com `\n`.
- Comentários (`:` no início) e campos desconhecidos são ignorados.
- `retry:` só é guardado se for só dígitos; caso contrário é ignorado (fica `""`).
- CRLF e LF são aceitos.
- `sse_formata` devolve `""` se `tipo`, `id` ou `retry` tiverem CR/LF, ou se `retry` não for só dígitos. Dado com CR/LF vira uma linha `data:` por linha.

## Limites conhecidos

- `shortcut:` CR isolado (sem LF) não quebra linha no parser; só CRLF e LF. Subir se um servidor real mandar CR puro.
- `shortcut:` `id` vale só no próprio evento; a spec manda persistir o last event id entre eventos. Subir se houver reconexão.
- `shortcut:` texto inteiro em memória, sem leitura por partes.
