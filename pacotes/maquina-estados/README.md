# maquina-estados

Máquina de estados com tabela de transições. Uma transição inválida é recusada com erro explícito, e o estado não muda.

- Código: `lib/`. Entrada: `lib/maquina_estados.ofs`.
- Testes: `bash pacotes/maquina-estados/tests/run.sh`.
- Estado: fora do registro do Quarry (sem `registry.json` nem entrada em `catalogo/`).

## Uso

- `maquina_nova(inicial)`: cria a máquina no estado `inicial`.
- `maquina_transicao(m, origem, evento, destino)`: declara a transição. Declarar o mesmo par `(origem, evento)` de novo troca o destino.
- `maquina_dispara(m, evento)`: aplica o evento ao estado atual e devolve um `Resposta` com `ok`, `estado` e `erro`.
- `maquina_estado(m)`: devolve o estado atual.

Em caso de recusa, `ok` é `false`, `erro` traz a mensagem e `estado` continua o mesmo.

## O que não faz

- Não tem callbacks de entrada e saída de estado.
- Não tem guardas (condição para aceitar a transição) nem efeitos colaterais.
- Não valida se os estados declarados existem; a tabela é só o que foi declarado.
- Busca linear: adequado a algumas centenas de transições.

Licença: Apache 2.0 (`LICENSE`).
