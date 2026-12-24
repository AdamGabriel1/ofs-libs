# markov

Aprende quais palavras seguem quais e gera texto novo parecido. Útil para dados de teste, jogos e brincadeiras.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {markov}`.

```ofs
attach {F:../lib/markov.ofs}

core main() {
    random.seed(42);
    forge m: Markov = markov_novo(1);
    markov_aprende(m, "o gato dorme no sofá");
    markov_aprende(m, "o cachorro dorme no quintal");
    echo(markov_gera(m));    // por exemplo: o gato dorme no quintal
}
```

## API

| Função | O que faz |
|---|---|
| `markov_novo(ordem: stone = 2) -> Markov` | Cadeia vazia. Ordem 1 da texto mais solto; 3 ou mais copia trechos inteiros do original se o texto for pequeno. |
| `markov_aprende(m: Markov, texto: obsidian) -> void` | Aprende um texto. Chame uma vez por frase ou paragrafo: o fim de cada chamada e um fim possivel para o texto gerado. |
| `markov_gera(m: Markov, max: stone = 50) -> obsidian` | Texto novo com no maximo `max` palavras. "" se nada foi aprendido. |

Tipos:

```ofs
monolith Markov { ordem: stone  contextos: Map<obsidian, stone>  seguintes: Array<Array<obsidian>> }
```

## Limites

- Pontuação fica grudada na palavra.
- Os espaços e as quebras de linha do original viram um espaço só.

## Testes

```bash
bash pacotes/markov/tests/run.sh
```

## Dependências

Nenhum outro pacote.
