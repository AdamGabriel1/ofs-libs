# ADR 0001: escopo do pacote json

Status: aceito (0.1.0).

## Contexto

A stdlib `json.ofs` faz parse e escrita de JSON, e seu erro dá a posição em bytes. Para editar configuração à mão, o usuário precisa de linha e coluna, e ler um campo com tipo errado precisa dizer qual campo e qual tipo.

## Decisão

- Pacote por cima da stdlib: usa `json.parse`, `json.get` e os construtores dela, sem copiar o parser.
- Erro de parse: a posição em bytes da stdlib vira linha e coluna. Coluna conta caracteres UTF-8.
- Leitura de campo: `ler_texto`, `ler_inteiro` e `ler_bool` devolvem monolith com `ok`, `erro` e `valor`, no mesmo formato de `HeapTopo` do pacote heap.
- Namespace `jsonx`, para não colidir com `json`.

## Consequências

- Campos não guardam posição. Se for preciso, o parser teria de registrar a posição de cada nó, o que é mudança na stdlib.
- Escrita e construção de JSON ficam com a stdlib; este pacote só lê.
- Sem leitura opcional nem `null` como valor até que alguém peça.
