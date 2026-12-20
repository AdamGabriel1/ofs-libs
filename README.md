# ofs-proptest-shrink

Testes com propriedades para OFS, com *shrinking* de inteiros e listas. Gera entradas aleatórias com semente fixa, então os resultados são reproduzíveis.

Biblioteca: `lib/ofsprop.ofs`. Exemplo de uso:

    ofsprop.start(42);
    cycle (fog i = 0; i < 500; i++) {
        // gera entradas com ofsprop.int_in(...), ofsprop.text(...) e verifica com ofsprop.check(...)
    }
    ofsprop.report();

Quando uma propriedade falha, o shrinking reduz a entrada até o menor caso que ainda falha. Também há saída em JSON: `ofsprop.json(true)`.

A API original (`start`, `int_in`, `text`, `check`, `report`) foi mantida.

## Testes

    bash tests/run.sh

O script usa o binário `ofs` do `PATH`, ou o valor de `OFS` se estiver definido.

## Licença

Apache-2.0. Veja `LICENSE`.
