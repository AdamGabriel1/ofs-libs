# ADR 0001: desenho do pacote atores

Status: aceito (0.1.0).

## Contexto

A OFS não traz atores pronto. O [ADR do paradigma](../../../../docs/adr/0002-paradigma-atores.md) mostra que a linguagem suporta o que ele usa.

## Decisão

- Uma fila só, em ordem de chegada, tratada por uma thread: o resultado é sempre o mesmo e o estado do ator não precisa de trava.
- Envio protegido por `Clasp`, que é o que permite mandar de outras plumes.
- `fila-trabalhos` não foi reaproveitado: ele reexecuta trabalhos por tempo e não tem dono, remetente nem estado por destinatário.
- Falha no tratador reinicia o ator com estado novo, até um limite, e fica registrada em `mortas`.

## Consequências

- Os atores não rodam em paralelo: `plume` serve para enviar mensagens, e o tratamento é numa thread só. O ganho é de organização, não de velocidade.
- Só `ator_envia` pode ser chamada de outra plume. Criar, parar e rodar atores, não.
- Os limites de desempenho estão no README, marcados com `shortcut:`.
