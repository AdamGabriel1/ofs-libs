# ulid

Identificadores ULID: 26 caracteres, ordenáveis por data de criação, com 48 bits de milissegundos e 80 bits aleatórios do sistema.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ulid}`.

```ofs
attach {F:../lib/ulid.ofs}

core main() {
    echo(ulid_valido(ulid_novo()));                       // true
    echo(ulid_ms("01ARYZ6S41TSV4RRFFQ69G5FAV"));          // 1469918176385
    forge g: UlidGer = ulid_gerador();
    echo(ulid_proximo(g) != ulid_proximo(g));             // true, e em ordem crescente
}
```

## API

| Função | O que faz |
|---|---|
| `ulid_novo() -> obsidian` | ULID novo com o relogio do sistema. Dois criados no mesmo milissegundo nao tem ordem garantida entre si: para isso use `ulid_proximo`. |
| `ulid_de_ms(ms: stone) -> obsidian` | ULID para um instante dado em milissegundos desde 1970. Vazio fora de 0..2^48-1. |
| `ulid_gerador() -> UlidGer` | Gerador monotonico para `ulid_proximo`. Nao compartilhe entre threads. |
| `ulid_proximo(g: UlidGer) -> obsidian` | Proximo ULID, sempre maior que o anterior do mesmo gerador, mesmo no mesmo milissegundo ou se o relogio voltar. |
| `ulid_proximo_ms(g: UlidGer, ms: stone) -> obsidian` | Igual a `ulid_proximo`, com o instante dado (para testes e importacao). |
| `ulid_normaliza(s: obsidian) -> obsidian` | Texto na forma canonica (maiusculas, I e L viram 1, O vira 0). Vazio se nao for um ULID. |
| `ulid_valido(s: obsidian) -> bool` | E um ULID (em qualquer caixa)? |
| `ulid_ms(s: obsidian) -> stone` | Milissegundos desde 1970 gravados no ULID, ou -1 se invalido. |

Tipos:

```ofs
monolith UlidGer { ultimo: stone  alto: stone  baixo: stone }
```

## Limites

- O gerador monotônico não deve ser compartilhado entre threads ou processos. O ULID revela quando foi criado.

## Testes

```bash
bash pacotes/ulid/tests/run.sh
```

## Dependências

Nenhum outro pacote.
