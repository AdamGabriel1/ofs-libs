# ADR 0001: atualizar snapshot só com ação explícita

## Status

Aceito.

## Contexto

A regra do pedido: "atualizar snapshot só com ação explícita. Nunca atualizar
automaticamente em CI". Ferramentas do gênero costumam oferecer
`SNAPSHOT_UPDATE=1` para regenerar — o que vira "atualizou sozinho" quando a
variável vaza para o CI.

## Decisão

- `sna_comparar` só lê; referência ausente é falha e o arquivo não é criado.
- A única escrita é `sna_salvar`/`sna_atualizar`, chamadas de propósito.
- **Não existe** variável de ambiente que autorize atualização — nem
  documentada, nem lida.
- `sna_igual` devolve só o bool para quem orquestra por conta própria; o
  log com diff fica em `sna_comparar`.

## Consequências

- O primeiro snapshot nasce de uma chamada `sna_salvar` deliberada (ou de um
  bootstrapping feito à mão pelo desenvolvedor).
- Nenhuma configuração de CI pode silenciosamente aceitar saídas novas.
