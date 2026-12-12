# ratelimit

Token bucket por chave, com estado limitado (usa lru)

- Código: `lib/`. Entrada: `lib/ratelimit.ofs`.
- API: `rl_nova(capacidade, taxa, tamanho) -> RateLimit` (`tamanho` = número de chaves no lru); `rl_permite(r, chave, agora_ms) -> bool` (consome uma ficha se houver). `agora_ms` deve ser monotônico (ex.: `chrono.mono_ms()`).
- Recarga: `taxa` fichas por segundo, sem passar de `capacidade`. Chaves que saem do lru voltam cheias.
- Validação: `rl_nova` lança erro (`quake`) se `capacidade < 1`, `taxa < 0` ou `tamanho < 1`.
- Uma thread só: `rl_permite` não tem trava. Chamadas concorrentes sobre o mesmo `RateLimit` podem perder fichas ou corromper o estado; use uma instância por thread ou proteja as chamadas externamente.
- Testes: `bash pacotes/ratelimit/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.1, release `quarry-ratelimit-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).
