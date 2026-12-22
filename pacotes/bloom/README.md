# bloom

Filtro de Bloom para textos. Diz "com certeza não está" ou "talvez esteja" usando poucos bits por item: a 1% de falso positivo, cerca de 10 bits.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {bloom}`.

```ofs
attach {F:../lib/bloom.ofs}

core main() {
    forge vistos: Bloom = bloom_novo(10000, 0.01);
    bloom_insere(vistos, "https://exemplo.com/a");
    echo(bloom_talvez(vistos, "https://exemplo.com/a"));   // true
    echo(bloom_talvez(vistos, "https://exemplo.com/b"));   // false
    echo(vistos.bits / 8);                                  // bytes usados: 11981
}
```

## API

| Função | O que faz |
|---|---|
| `bloom_novo(itens: stone, taxa: crystal) -> Bloom` | Filtro dimensionado para `itens` elementos com a taxa de falso positivo dada (ex.: 0.01). ok=false com itens < 1, taxa fora de (0, 1) ou filtro acima de 2^33 bits. |
| `bloom_insere(b: Bloom, s: obsidian) -> bool` | Insere o texto. Devolve true se algum bit mudou, isto e, se com certeza ele nao estava. |
| `bloom_talvez(b: Bloom, s: obsidian) -> bool` | false = com certeza nao foi inserido; true = talvez. |
| `bloom_une(a: Bloom, b: Bloom) -> bool` | Une `b` em `a`. false (sem alterar) se os dois nao tiverem os mesmos bits e funcoes. `a.inseridos` vira a soma, que pode contar repetidos. |
| `bloom_ocupacao(b: Bloom) -> crystal` | Fracao de bits ligados (0 a 1). Acima de 0.5 a taxa de falso positivo passa da planejada. |
| `bloom_exporta(b: Bloom) -> obsidian` | Filtro em texto: "bloom1:bits:funcoes:inseridos:hex". |
| `bloom_importa(s: obsidian) -> Bloom` | Le o que `bloom_exporta` gerou. ok=false se o texto estiver corrompido ou com tamanho que nao bate. |

Tipos:

```ofs
monolith Bloom { ok: bool  bits: stone  funcoes: stone  inseridos: stone  palavras: Array<stone> }
```

## Limites

- Não dá para remover itens nem listar o que foi inserido.
- Passar da quantidade planejada aumenta os falsos positivos. Acompanhe com `bloom_ocupacao`.
- O hash não é criptográfico: quem escolhe as entradas pode provocar falsos positivos.

## Testes

```bash
bash pacotes/bloom/tests/run.sh
```

## Dependências

Nenhum outro pacote.
