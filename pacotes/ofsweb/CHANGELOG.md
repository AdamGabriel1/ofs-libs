# Changelog — ofsweb

Formato: versão, data e o que mudou. Versões publicadas no registro do Quarry em `registry.json`.

## Não publicado

- Fase 2 (cookies, sessões, hooks, formulários, keep-alive, `serve_pool`, CSP) está no código e nos testes, mas não está na versão 0.1.0 publicada.
- Correção: cada conexão liberava só parte da memória (o buffer de requisição, ~73 KB, nunca era liberado). Agora `handle_client`, `tcp_accept`, `set_recv_timeout` e `respond_chunked` liberam suas alocações.
- Correção: `req.body` de corpo chunked é uma cópia, não aponta para o buffer liberado.
- Documentação: caminho e porta do exemplo, leitura de headers e CSP.
- Limite conhecido (memória): medido com um servidor mínimo (uma rota GET, `ofs run`, 1500 requisições via curl), o RSS foi de 25.928 kB para 36.968 kB, crescimento linear de ~7,4 KB por requisição, sem estabilizar. A causa está no runtime: strings temporárias (`+`, `ofs_str_substr`, `split`) são alocadas com `ofs_alloc` e nunca liberadas, e `bedrock`/`abyss` não as liberam. Liberar explicitamente cada string de `parse`, `dispatch` e `serialize` exige mudar a propriedade dos valores de `Request` e `Response`; isso não foi feito neste branch. Atualizar quando o runtime tiver coletor ou quando essas strings tiverem dono explícito.
- Testes: `tests/run.sh` com 77 PASS e `test_site.sh` passou duas vezes seguidas.

## 0.1.0 — 2026-12-07 (beta)

- Primeira publicação no registro do Quarry.
