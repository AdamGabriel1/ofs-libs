# eventos

Assinatura e emissão de eventos por tópico, com entrega síncrona.

- Código: `lib/`. Entrada: `lib/eventos.ofs`.
- Testes: `bash pacotes/eventos/tests/run.sh`.
- Estado: fora do registro do Quarry (sem `registry.json` nem entrada em `catalogo/`).

## Uso

`evento_novo()`, `evento_assina(b, topico, assinante)`, `evento_cancela(b, topico, assinante)`, `evento_emite(b, topico, msg, entrega)`.

`evento_emite` chama `entrega(assinante, msg)` para cada assinante do tópico, na própria chamada, e devolve quantos receberam. Sem assinantes, devolve `0`.

## O que não faz

- Não tem fila: a entrega acontece na hora ou não acontece.
- Não é assíncrono: não há threads, tarefas nem espera.
- Não garante ordem de entrega. Cancelar troca o par com o último.
- Não filtra tópicos por padrão (`pedido.*`) nem guarda o último evento.
- Não permite cancelar assinatura dentro de `entrega` durante a emissão.
- Busca linear: adequado a algumas centenas de assinaturas.

Licença: Apache 2.0 (`LICENSE`).
