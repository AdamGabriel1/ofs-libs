# retry

Retry com backoff exponencial, jitter e prazo absoluto

- Código: `lib/`. Entrada: `lib/retry.ofs`.
- Testes: `bash pacotes/retry/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.1, release `quarry-retry-0.1.0`).

## Parâmetros

- `tentativas`: total de chamadas da operação (a primeira conta). `<= 0` não executa nada: `ok = false`, `feitas = 0`.
- `base_ms`: espera base do backoff. `< 0` é tratado como `0`.
- `prazo_ms`: prazo absoluto em ms. `0` significa sem prazo.
- Licença: Apache 2.0 (`LICENSE`).
