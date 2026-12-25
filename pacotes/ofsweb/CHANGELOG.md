# Changelog — ofsweb

Formato: versão, data e o que mudou. Versões publicadas no registro do Quarry em `registry.json`.

## 1.0.0 — 2026-12-25

- `Cache-Control: no-store` em resposta que grava cookie; cabeçalho `Date`; mais textos de status.
- Primeira versão estável: a API só muda de forma incompatível numa 2.0.

## 0.1.1 — 2026-12-25

- Tudo o que está em "Não publicado" abaixo, até a 0.1.0, entra nesta versão.
- Estáticos binários (PNG, JPEG, GIF, WebP, ICO, WOFF2) são enviados inteiros. Antes o corpo parava no primeiro byte NUL.
- Envio com `MSG_NOSIGNAL`: cliente que desconecta no meio da resposta não gera `SIGPIPE`.

## Não publicado

- Rotas por expressao regular: `get_re` e `on_re` (usa o pacote `regex` de `ofs-libs`). Teste em `tests/test_rotas_re.sh`.
- Limite de estatico por aplicacao: `static_max_bytes(app, n)` (padrao 16 MiB), no lugar da constante fixa.
- Mensagem de bind com o motivo (ex.: "porta ja esta em uso" para errno 98, "permissao negada" para 13). Teste em `tests/test_bind_error.sh`.
- Exemplos (`examples/app.ofs`, `examples/site/app.ofs`) saem com o codigo de `serve` quando a porta nao abre.
- Correcao (teste): `tests/test_security.sh` fazia cada pedido do laco is_dir esperar 5 s (keep-alive); agora manda `Connection: close`.
- Teste: corpo com os 256 valores de byte e arquivo binario de 8 KiB lidos por `body_byte` (`tests/test_body_bytes.sh`, CA-B04 e CA-B05).
- Documentacao: `serve_pool` sob `ofs run` nao responde (medido); README indica `serve` como alternativa nesse modo.
- Documentacao: README atualizado (sessoes em disco ja existem; pipelining, HTTPS e NUL no body sao decisoes registradas).
- Sessões em disco (opcional): `session_store(app, pasta)` grava um arquivo por sessão (pasta 0700, arquivo 0600); `session_store(app, "")` volta para a memória (padrão). `session_ttl(app, segundos)` define a expiração (padrão 1800 s, contada da última gravação) nos dois armazenamentos. Testes em `tests/test_sessions.ofs` e `tests/test_sessions.sh`.
- Mudança de formato: o id de sessão agora são 32 dígitos hexadecimais (antes, 16 bytes aleatórios crus). Todo cookie `ofs_sid` é validado antes de ser usado; id inválido vira sessão nova.
- Consolidação: `ofs-libs/pacotes/ofsweb` era uma cópia divergente. As correções que só existiam lá (hooks que lançam viram 500, link simbólico fora de `public/`, sessão criada só na primeira gravação, `static_dir` com barra normalizada, liberação de `ofs_alloc` em `tcp_listen`/`respond_chunked`, `req.body` copiado) foram trazidas para cá; agora este repositório é o canônico e a cópia em `ofs-libs` é espelho.
- Testes e documentação: `tests/test_e15.ofs` e o caso E15-1 (link simbólico) em `tests/test_security.sh`; pipelining em `tests/test_phase2.sh` aceita uma ou duas respostas (depende da leitura do servidor); `docs/https.md` (proxy reverso Caddy e nginx; o padrão `127.0.0.1` é verificado por `test_http.sh`, CA-BIND).
- Correção (segurança): link simbólico dentro de `public/` que aponta para fora da pasta servia o arquivo de destino. Agora o caminho real (`realpath`) deve ficar dentro da pasta; senão, 404. Teste em `tests/test_security.sh`.
- Correção: exceção em hook `before` ou `after` derrubava a resposta sem tratamento; agora vira 500 genérico e a mensagem vai só para o stderr. Teste em `tests/test_e15.ofs`.
- Correção: sessão só é criada no primeiro `session_set`; requisições sem cookie não enchem a memória do store.
- Correção: `tcp_listen` libera a memória de `ofs_alloc` (endereço e opção) em todos os caminhos.
- Correção: `static_dir(app, "public")` sem barra final é normalizado para `public/`.
- Correção: `handle_request` retornava `return;` em função que devolve `stone` (agora `return 0;`).
- Documentação: limite do corpo chunked (buffer bruto por conexão, antes da decodificação) no README.
- Fase 2 (cookies, sessões, hooks, formulários, keep-alive, `serve_pool`, CSP) está no código e nos testes, mas não está na versão 0.1.0 publicada.
- Correção: cada conexão liberava só parte da memória (o buffer de requisição, ~73 KB, nunca era liberado). Agora `handle_client`, `tcp_accept`, `set_recv_timeout` e `respond_chunked` liberam suas alocações.
- Correção: `req.body` de corpo chunked é uma cópia, não aponta para o buffer liberado.
- Documentação: caminho e porta do exemplo, leitura de headers e CSP.
- Limite conhecido (memória): medido com um servidor mínimo (uma rota GET, `ofs run`, 1500 requisições via curl), o RSS foi de 25.928 kB para 36.968 kB, crescimento linear de ~7,4 KB por requisição, sem estabilizar. A causa está no runtime: strings temporárias (`+`, `ofs_str_substr`, `split`) são alocadas com `ofs_alloc` e nunca liberadas, e `bedrock`/`abyss` não as liberam. Liberar explicitamente cada string de `parse`, `dispatch` e `serialize` exige mudar a propriedade dos valores de `Request` e `Response`; isso não foi feito neste branch. Atualizar quando o runtime tiver coletor ou quando essas strings tiverem dono explícito.
- Testes: `tests/run.sh` com 77 PASS e `test_site.sh` passou duas vezes seguidas.

## 0.1.0 — 2026-12-07 (beta)

- Primeira publicação no registro do Quarry.
