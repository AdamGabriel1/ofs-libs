# bench

Mede a duração de uma execução de função em milissegundos, com `chrono.mono_ms()`.

- `bench_mede(operacao: vein() -> bool) -> stone`: chama `operacao` uma vez e devolve o tempo em ms.
  O valor de retorno de `operacao` é descartado; só o tempo importa.

Não faz média nem aquecimento: para comparar, o chamador repete e tira a média.
