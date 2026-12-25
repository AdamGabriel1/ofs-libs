# Changelog — processo

## 0.1.1 — 2026-12-25

- Saída e erro vão para arquivos temporários e são limitados por `max_saida` (16 MiB por padrão).

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `processo.executar(cmd, args, limite_s) -> ProcessoResultado`.
- Argumentos em lista, sem shell (`process.run` da stdlib sobre `posix_spawnp`).
- Tempo limite imposto pelo binário `timeout` do sistema (POSIX). Não funciona no Windows sem `timeout` instalado.
