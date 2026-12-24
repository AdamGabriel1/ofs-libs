# snowflake

Ids numéricos que crescem com o tempo e cabem em um `BIGINT`, gerados em várias máquinas sem combinação pela rede.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {snowflake}`.

```ofs
attach {F:../lib/snowflake.ofs}

core main() {
    forge g: Snowflake = sf_novo(1);
    forge a: stone = sf_proximo(g);
    forge b: stone = sf_proximo(g);
    echo(b > a);                      // true
    echo(sf_partes(a).maquina);       // 1
}
```

## API

| Função | O que faz |
|---|---|
| `sf_novo(maquina: stone, epoca: stone = 1704067200000) -> Snowflake` | Gerador para a `maquina` (0 a 1023, unica por processo). `epoca` em milissegundos desde 1970; o padrao e 1/1/2024. Nao mude a epoca depois de gerar ids. |
| `sf_em(g: Snowflake, agora: stone) -> stone` | Id para o instante `agora`, em milissegundos. -1 se os 4096 deste milissegundo acabaram, se o relogio voltou ou se a data nao cabe: tente de novo depois. |
| `sf_proximo(g: Snowflake) -> stone` | Proximo id. Espera ate 5 segundos se o relogio do sistema voltar; se voltar mais que isso, interrompe com erro. |
| `sf_partes(id: stone, epoca: stone = 1704067200000) -> SnowflakePartes` | Separa um id: instante em milissegundos desde 1970, maquina e sequencia. Use a mesma epoca da geracao. |

Tipos:

```ofs
monolith Snowflake { maquina: stone  epoca: stone  ultimo: stone  seq: stone }
monolith SnowflakePartes { instante: stone  maquina: stone  seq: stone }
```

## Limites

- Cada processo precisa de um número de máquina só dele; o pacote não distribui esses números.
- O id revela o instante em que foi criado.
- Em JavaScript, passe o id como texto: ele não cabe em `Number`.

## Testes

```bash
bash pacotes/snowflake/tests/run.sh
```

## Dependências

Nenhum outro pacote.
