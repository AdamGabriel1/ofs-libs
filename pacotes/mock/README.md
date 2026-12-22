# mock

Dublês para testes: respondem o que o teste mandou, em qualquer ordem ou por argumento, lançam erros e anotam cada chamada para conferir depois.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {mock}`.

```ofs
attach {F:../lib/mock.ofs}

// O codigo testado recebe a dependencia como parametro.
vein saudacao(id: obsidian, busca_nome: vein(obsidian) -> obsidian) -> obsidian { return "Ola, " + busca_nome(id); }

core main() {
    forge m: Mock = mock_novo("busca_nome");
    mock_quando(m, ["7"], "Ana");
    echo(saudacao("7", geode (id: obsidian) -> obsidian { return mock_chama(m, [id]); }));   // Ola, Ana
    echo(mock_confere(m, ["7"]) == "");                                                       // true: chamado uma vez
}
```

## API

| Função | O que faz |
|---|---|
| `mock_novo(nome: obsidian, estrito: bool = false) -> Mock` | Duble que responde "" ate receber instrucoes. Com `estrito`, chamada sem regra e erro (quake). |
| `mock_responde(m: Mock, valor: obsidian) -> void` | Resposta para qualquer chamada sem regra propria. |
| `mock_sequencia(m: Mock, valores: Array<obsidian>) -> void` | Respostas em sequencia, uma por chamada. A ultima se repete. |
| `mock_quando(m: Mock, args: Array<obsidian>, valor: obsidian) -> void` | Resposta para argumentos exatos. "*" num argumento aceita qualquer valor. A regra mais nova vence. |
| `mock_quando_lanca(m: Mock, args: Array<obsidian>, erro: obsidian) -> void` | Lanca `erro` para esses argumentos. |
| `mock_chama(m: Mock, args: Array<obsidian>) -> obsidian` | Ponto de entrada do duble: anota a chamada e devolve a resposta combinada (ou lanca o erro combinado). Chame dentro do geode passado ao codigo testado. |
| `mock_total(m: Mock) -> stone` | Quantas vezes foi chamado. |
| `mock_vezes(m: Mock, args: Array<obsidian>) -> stone` | Quantas vezes foi chamado com esses argumentos ("*" aceita qualquer valor). |
| `mock_args(m: Mock, i: stone) -> Array<obsidian>` | Argumentos da chamada `i` (0 = primeira, -1 = ultima). Fora da faixa devolve lista vazia. |
| `mock_confere(m: Mock, args: Array<obsidian>, vezes: stone = 1) -> obsidian` | Confere o numero de chamadas com esses argumentos. Devolve "" ou uma mensagem com o que foi chamado, pronta para ofstest_igual(nome, mock_confere(...), ""). |
| `mock_limpa(m: Mock) -> void` | Esquece as chamadas e recomeca a sequencia. As respostas combinadas ficam. |

Tipos:

```ofs
monolith MockRegra { args: Array<obsidian>  valores: Array<obsidian>  erro: obsidian  usos: stone }
monolith Mock { nome: obsidian  chamadas: Array<Array<obsidian>>  regras: Array<MockRegra>  padrao: Array<MockRegra> }
```

## Limites

- O código testado precisa receber a dependência como parâmetro: a linguagem não permite trocar uma função já ligada.
- Argumentos e respostas são texto. Converta outros tipos dentro do `geode`.

## Testes

```bash
bash pacotes/mock/tests/run.sh
```

## Dependências

Nenhum outro pacote.
