# ADR 0001: escopo do pacote processo

Status: aceito (0.1.0).

## Contexto

A stdlib (`ofs/stdlib/process.ofs`) tem `process.run(cmd, argv, stdin)`, que usa `posix_spawnp` sem shell e devolve `ProcResult` com `exit_code`, `stdout` e `stderr`. Não há primitiva de tempo limite: `wait` é `waitpid` bloqueante, e não há `kill` nem `WNOHANG` na API pública.

## Decisão

1. Uma função, `processo.executar(cmd, args, limite_s)`, que devolve um monolith `ProcessoResultado`.
2. Tempo limite imposto envolvendo o comando com `timeout -k 1 <s> cmd args...`, sem shell. Mantém a lista de argumentos e não exige código novo na stdlib.
3. Fora do escopo: stdin, variáveis de ambiente, diretório de trabalho, execução em streaming, cancelamento externo, suporte Windows e kill por handle. Entram quando houver caso de uso.

## Consequências

- Depende de `timeout` no sistema (coreutils). Em Windows o pacote não impõe limite.
- Um filho que sai com código 124 é reportado como esgotado.
- Quando a stdlib ganhar espera com tempo limite, a implementação troca dentro de `lib/processo.ofs` sem mudar a API.
