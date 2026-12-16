# proptest

Testes baseados em propriedades: roda uma propriedade N vezes com entradas geradas e, em falha, encolhe o contra-exemplo.

- Código: `lib/proptest.ofs`. Entrada: `lib/proptest.ofs`.
- Testes: `bash pacotes/proptest/tests/run.sh`.
- Dependência: `pacotes/random/` (`random.secure_bytes`, usado só para gerar a semente nova).
- Estado: beta.

## Uso

`proptest_inteiro(nome, vezes, semente, lo, hi, prop)` e `proptest_texto(nome, vezes, semente, max, prop)` devolvem `true` se a propriedade passa em todos os casos. A propriedade é uma `vein` que recebe o valor e devolve `bool`.

Na primeira falha, imprime a semente, o número do caso, o valor original e o contra-exemplo encolhido. Para reproduzir, passe a mesma semente.

`proptest_semente()` devolve uma semente nova de 31 bits (de `random`). `pt_gerador(semente)` e `pt_inteiro`, `pt_texto`, `pt_lista` são os geradores de baixo nível.

## Limites

- O gerador é um LCG de 31 bits: reproduzível, não criptográfico.
- O encolhimento é busca binária e assume falha monótona (inteiro: se x falha, x+1 também; texto: se um prefixo falha, o maior também). Sem isso, o resultado é um contra-exemplo, não necessariamente o menor.
- O texto encolhe só o comprimento (prefixo); os caracteres não são simplificados.
- Sem `%` na linguagem: o módulo é feito com `/`.

Licença: Apache 2.0 (`LICENSE`).
