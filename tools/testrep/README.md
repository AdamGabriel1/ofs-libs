# testrep

Roda cada `*.ofs` de uma pasta com `ofs run` e compara a saída com o `.expected` ao lado. `ofs test` não mostra diferença, por isso este script existe.

- Código: `lib/testrep.sh` (bash, sem dependência além de `ofs`, `diff`, `sed`, `timeout`).
- Testes do pacote: `bash pacotes/testrep/tests/run.sh`.

## Uso

```
bash pacotes/testrep/lib/testrep.sh [-o relatorio.html] pasta
```

- Roda cada `*.ofs` da pasta com `OFS_SEMI=warn OFS_CRYSTALLIZE=0 NO_COLOR=1`, a partir da própria pasta.
- Stdout e stderr são comparados juntos com o `.expected`.
- Imprime `OK` ou `FALHA` por arquivo, o diff unificado de cada falha e um resumo.
- Código de saída: `0` tudo ok; `1` alguma falha; `2` uso incorreto, pasta inexistente ou `ofs` fora do PATH.
- Falha também quando o `ofs run` sai com código diferente de 0, ou quando falta o `.expected`.
- `-o arquivo.html` gera um relatório HTML simples, com o conteúdo escapado.

## Decisão: bash em vez de OFS

Bash faz o que é preciso com `diff -u`, códigos de saída e `sed` para escapar HTML, sem reimplementar nada. Os outros pacotes já usam bash nos `run.sh`.

## Comportamento verificado do `ofs run` 3.0.11

- Sucesso: exit 0.
- Erro de compilação ou runtime: exit 1, mensagem no stdout.
- `exit(n)` no script: o código `n` é repassado.

## Limitações

- Sem timeout configurável; usa 600 s fixos.
- Não compara stdout e stderr em separado.
