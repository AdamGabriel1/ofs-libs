# processo

Executa um comando externo e devolve stdout, stderr, código de saída, duração e se o tempo limite foi atingido.

- Código: `lib/`. Entrada: `lib/processo.ofs`.
- Testes: `bash pacotes/processo/tests/run.sh`.
- Estado: beta. Sem dependências além de `timeout` (coreutils) no sistema.

## Uso

```
attach {F:lib/processo.ofs}
forge a: Array<obsidian> = [];
ofs_array_push(a, "-l");
ofs_array_push(a, "/tmp");
forge r: ProcessoResultado = processo.executar("ls", a, 10);
// r.ok, r.codigo, r.stdout, r.stderr, r.duracao_ms, r.tempo_esgotado
```

- `cmd` é o programa; `args` são argumentos literais. Nada passa por shell, então espaços e `;` nos argumentos são inofensivos.
- `limite_s` é o tempo limite em segundos, inteiro, `>= 1`. Ao estourar, o processo recebe SIGTERM e, após 1 s, SIGKILL. `tempo_esgotado` fica `true` e `codigo` é 124 ou 137.
- Comando vazio ou limite menor que 1 não executam: `ok = false`, `codigo = -1`.

## Aviso de segurança

- O pacote executa programas do sistema com os privilégios do processo atual. Nunca monte `cmd` ou `args` a partir de entrada não confiável sem validação, principalmente se o programa chamado interpretar argumentos (ex.: `sh -c`).
- Passar a lista de argumentos evita injeção por shell, mas não impede o programa chamado de fazer o que foi pedido.
- `tempo_esgotado` é inferido do código de saída do `timeout`: um programa que sai sozinho com 124 aparece como esgotado.
- Saída é lida inteira na memória; um programa que gera muito dado consome memória proporcional.

## Limitações

- A stdlib do OFS não expõe kill nem espera com tempo limite; por isso o pacote usa `timeout`. Sem ele no `PATH`, o comando não roda e `codigo` é -1.
- Só POSIX. No Windows o tempo limite não é imposto por este pacote.

## Captura da saída

`stdout` e `stderr` vão para arquivos temporários (`mktemp`), lidos ao fim e apagados: `stderr` grande não trava o filho, e um neto que sai do grupo (`setsid`) não segura a chamada. Cada um é devolvido até `max_saida` bytes (quarto argumento, padrão 16 MiB). Precisa de `sh`, `timeout`, `mktemp` e `head`.
