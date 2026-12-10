# cor-terminal

Sequências ANSI de estilo e cor para terminal: negrito, sublinhado, cores de 256 (texto e fundo) e reset, com um modo global ligado/desligado.

- Código: `lib/`. Entrada: `lib/cor_terminal.ofs`.
- Testes: `bash pacotes/cor-terminal/tests/run.sh`.
- Estado: beta. Sem dependências.

## Não detecta terminal

A linguagem OFS não tem `isatty`, então esta biblioteca **não detecta se a saída é um terminal**. O chamador decide: ele chama `cor_ativa(true)` ou `cor_ativa(false)`. Por padrão o modo está desligado, então sem chamada explícita sai texto puro.

`cor_modo_ambiente()` lê a variável `NO_COLOR` e devolve `true` se a cor pode ficar ligada. Ele é opcional e não substitui a decisão do chamador: o chamador pode combinar as duas coisas, por exemplo `cor_ativa(cor_modo_ambiente())` quando já sabe que a saída é um terminal.

## Uso

```
attach {F:lib/cor_terminal.ofs}

cor_ativa(true);
echo(cor_negrito("aviso"));                          // ESC[1m aviso ESC[0m
echo(cor_fg_256("erro", 196));                       // ESC[38;5;196m erro ESC[0m
echo(cor_formata("ok", cor_seq_negrito() + cor_seq_fg(2) + cor_seq_bg(0)));

cor_ativa(false);
echo(cor_negrito("aviso"));                          // aviso (texto puro)
```

## Funções

| Função | Devolve |
| --- | --- |
| `cor_ativa(modo: bool)` / `cor_ativo()` | define / lê o modo global (padrão: desligado) |
| `cor_modo_ambiente()` | `true` se `NO_COLOR` estiver ausente ou vazio |
| `cor_seq_reset()`, `cor_seq_negrito()`, `cor_seq_sublinhado()` | sequência pura, ou `""` com modo desligado |
| `cor_seq_fg(n)`, `cor_seq_bg(n)` | sequência de cor de texto/fundo, `n` de 0 a 255; fora da faixa devolve `""` |
| `cor_formata(texto, sequencias)` | `sequencias + texto + reset` |
| `cor_negrito(t)`, `cor_sublinhado(t)`, `cor_fg_256(t, n)`, `cor_bg_256(t, n)` | texto já formatado com reset |

Para combinar estilos, some as sequências e passe para `cor_formata`. Aninhar as funções de texto não funciona: o reset interno desfaz o estilo externo.

## Relação com a stdlib `terminal_colors`

A stdlib `terminal_colors` cobre as 16 cores básicas (`ansi_red()`, `echo_red()`, `color_echo()` etc.) e não tem estilos nem 256 cores. Esta biblioteca não redefine nenhum desses nomes: usa o prefixo `cor_`. Os dois podem ser anexados juntos.

## Limites

- Só negrito, sublinhado, cores de 256 e reset. Sem itálico, sem cores RGB.
- `cor_modo_ambiente()` declara seu próprio `getenv` em vez de usar `ofs_getenv` do foundation: sem o foundation anexado, `ofs_getenv` devolve `""` para qualquer variável em `ofs run`.

Licença: Apache 2.0 (`LICENSE`).
