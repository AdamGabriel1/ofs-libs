# Análise dos pacotes — 2026-12-10

Análise de leitura de 53 pacotes em `pacotes/`, feita por subagentes. Nenhum arquivo de código foi alterado.
"Verificado" = reproduzido com `ofs run` em scratchpad. "Lido" = achado por leitura, não executado.

Severidade: **alta** (dado perdido, segurança, crash ou corrupção), **média** (comportamento errado ou
risco real com condição específica), **baixa** (qualidade, documentação, desempenho).

## Situação em 2026-12-25

As tabelas abaixo são o retrato de 2026-12-10. **Resolvido**, conferido no código e nos testes:

- `processo`: saída e erro em arquivos temporários, com limite de tamanho.
- `ofsweb`: estático com NUL, `throw` em hook, link simbólico para fora da pasta, expiração de sessão, `no-store` em cookie.
- `static` (binários e ETag), `http-cliente` (cabeçalhos em redirecionamento e resposta truncada).
- `env`/`ini` (`#` colado ao valor), `uuid`, `slug`, `cli`, `glob`, `semver`, `ratelimit`, `hex`, `toml`, `multipart`.
- `markdown` e `docsite` (desempenho, ênfase aninhada, erro de gravação).
- `json` (limite de aninhamento), `redis`, `jwt`, `log`, `websocket` (prazos), `tar`, `sqlcli`, `compressao` (licença).

**Mantido por decisão**, com o comportamento descrito no README de cada pacote: código 124/137 ambíguo no `processo`;
formas `-n5` e `-x=5` no `cli`; ponteiros crus em `hex`/`compressao`; `random` encerra o processo sem entropia;
servidor sequencial e sem `Range` no `ofsweb`; `redis` sem reautenticação automática; redação do `log` por nome;
recursão à esquerda no `pcombinator`; desempenho quadrático de `docsite`/`markdown` no `ofs run`.

**Aberto, de baixa prioridade:** testes de `compressao` para erros em bloco dinâmico; o teste de interoperabilidade é
pulado sem `python3`.

## Alta

| Pacote | Achado | Evidência | Estado |
|---|---|---|---|
| processo | stderr acima de ~200 KB trava o filho; resultado vira timeout com stdout vazio | `lib/processo.ofs:55`; `process.ofs:246-247` (leitura sequencial) | verificado |
| processo | neto com `setsid` segura a chamada além do limite; limite de 1 s levou 15 s | `lib/processo.ofs:55`; README:21 promete matar o processo | verificado |
| ofsweb | arquivo estático com NUL é servido truncado (6 bytes → corpo de 2) | `lib/ofsweb.ofs:498`, `mime_of` linha 470 | verificado |
| ofsweb | `throw` em hook `before` derruba o processo (sem catch no dispatch) | `lib/ofsweb.ofs:370-379`, `serve` 1030-1043 | verificado |
| http-cliente | redirecionamento reenvia `Authorization` e `Cookie` a outro host | `lib/` (ver relatório) | lido |
| http-cliente | resposta truncada sai com `ok=true` (sem checagem de Content-Length) | `lib/` | lido |
| sqlcli | consulta "somente leitura" grava no banco (`migra` cria histórico antes de `query_only`) | `sqlcli.ofs`; `migra` | lido |
| env | `#` ou `;` sem aspas corta o valor: `SENHA=abc#123` vira `abc` | `ini/lib/ini.ofs:20-33` (herdado por `env/lib/env.ofs:23-25, 65-67`) | lido |
| static | binários truncados no primeiro NUL, com status 200; ETag calculado sobre o arquivo inteiro | `lib/static.ofs` | lido |
| semver | pré-release de versão futura casa com faixa estável (`2.0.0-rc.1` com `^1.0.0`) | `lib/semver.ofs` | lido |
| pcombinator | recursão à esquerda derruba o processo (segfault) | ADR 0001:15 | reproduzido |
| regex | suíte sai com exit 139 no runtime padrão; causa não isolada | `tests/` | relatado |
| redis | relato de segfault do runtime numa sequência de respostas; caminho de liberação suspeito | `redis_resp.ofs:446-453`, `:336-355` | não reproduzido |
| compressao | código portado do MOON; README diz que houve autorização, mas não há texto; CHANGELOG raiz diz "fora do registro até a autorização", `registry.json` diz publicado | `README.md:12-15`, `NOTICE:17-19`, `CHANGELOG.md:12,36`, `registry.json:873-892` | lido (risco de licença, sem julgamento jurídico) |

## Média

| Pacote | Achado | Evidência | Estado |
|---|---|---|---|
| uuid | variante do v4/v7 vem de `random.int` (xoshiro, não criptográfico); claim diz `secure_bytes` | `uuid.ofs:37, :46` | lido |
| uuid | `uuid_valida` rejeita maiúsculas; RFC 9562 §4 aceita; teste fixa o comportamento | `uuid.ofs:50-52, :61-62`; `test_uuid.ofs:35` | lido |
| uuid | v7 sem contador monotônico dentro do mesmo ms | `uuid.ofs:42-48` | lido |
| slug | NFD (letra + acento combinante) vira separador: `café s` → `cafe-s` | `slug.ofs:26-49` | verificado |
| slug | tabela de acentos pequena (ü, ñ, ø viram `-`); não listado em Limites | README:22 | lido |
| cli | UTF-8 em flag curta quebra por byte: `-é` gera chaves com bytes inválidos | `lib/cli.ofs:31-35` | verificado |
| cli | `-x=5` e `-n5` viram flags silenciosamente | `lib/cli.ofs:31-35` | verificado |
| cli | arrays do chamador acumulam entre chamadas (sem reset) | `cli_parse` só faz push | verificado |
| cli | `--x` e `--x=true` são indistinguíveis | `lib/cli.ofs:25, 34` | lido |
| compressao | entrada inválida: funções públicas aceitam ponteiro cru; `bytes.ler` sem limite | `bytes.ofs:14-34, 109-111` | lido |
| compressao | teste de interop com zlib é pulado sem python3 (SKIP, suíte passa) | `tests/run.sh:42-44` | lido |
| compressao | erros do bloco dinâmico (nlen>286, ndist>30, etc.) sem teste direto | `inflate.ofs:239-257, 294, 298` | lido |
| hex | `hex_decode` não recebe capacidade de `out` | `lib/hex.ofs:52, 62-68` | lido |
| hex | README diz que erro não escreve no destino; teste não confere o buffer após -1 | README:30-31; `test_hex.ofs:85-89` | lido |
| random | `hex_val`-like `_hexval` assume minúsculas (acoplado à stdlib) | `lib/random.ofs:18-21` | lido |
| random | falha de entropia encerra o processo (`exit 1`), que derruba servidor longo | ADR 0001 | trade-off, lido |
| ofsweb | `serve` sequencial: cliente ocioso segura até 5 s; gotejando até 30 s | `lib/ofsweb.ofs:1030-1043`, `:91-92` | lido |
| ofsweb | timeouts com 0 desligam o limite de envio | `ofsweb_sock.ofs:24, 103-112` | lido |
| ofsweb | sessões sem TTL; evicção FIFO em 1000 deixa cliente anônimo derrubar sessões alheias | `lib/ofsweb.ofs:578, 1025` | lido |
| ofsweb | sem `Cache-Control` nem `Date`; resposta com sessão pode ser cacheada | `head_block` 239-255 | lido |
| ofsweb | estático sem contenção de symlink (commit 842ed9e corrigiu só em `static`) | `static_file` 485-499 | lido |
| ofsweb | leitura de estático inteira por requisição, sem ETag/Range | linha 498 | lido |
| ofsweb | `is_dir` vaza 1 byte por requisição de estático | `lib/ofsweb.ofs:514-521` | lido |
| redis | `max_total` não limita nós de array (`*65536` aninhado) | `redis_resp.ofs:426-458` | lido |
| redis | `-ERR` vira `status 0` em AUTH/SELECT; senha errada parece sucesso | `redis_cliente.ofs:251-278` | lido |
| redis | reconexão manual não reemite AUTH/SELECT | `redis_cliente.ofs:210-212` | lido |
| redis | prazo com granularidade de 1 s; connect fora do prazo | `redis_cliente.ofs:192-229` | lido |
| env | chaves sob `[secao]` somem sem aviso | `env.ofs:25, 61, 67` | lido |
| env | erro de parse deixa dados parciais nos arrays; reuso de arrays falha | `ini.ofs:79, 100`; `env.ofs:49-51` | lido |
| env | `fs.exists`/`fs.read` sem tratamento de erro | `env.ofs:55-56` | lido |
| env | depende de `getenv` devolver null para ausente; comentário em cor-terminal sugere que não | `env.ofs:11-14`; `cor_terminal.ofs:9-11` | não verificado |
| processo | falha de spawn perde a mensagem (`last_error` não é copiado) | `lib/processo.ofs:40, 55-59` | lido |
| processo | `tempo_esgotado` marca também exit 124/137 do próprio filho | `lib/processo.ofs:60` | lido |
| processo | captura de saída sem teto (5 MB ok em 314 ms) | `lib/processo.ofs:58-59`; README:29 | verificado |
| glob | `?` casa um byte, não um caractere; `glob_match("?", "á")` = false | `glob.ofs:39-42` | verificado |
| glob | backtracking sem teto com vários `**` (segundos) | `glob.ofs:13-38`; `shortcut` linha 4 | medido de forma agregada |
| glob | `fs.join`/`fs.walk` não declarados no `ofs.claim` | `ofs.claim:1-9`; `glob.ofs:56-58` | lido |
| docsite | falhas de `fs.read`/`fs.write` engolidas; CLI sai com 0 mesmo com página vazia | `lib/docsite.ofs:304, 314, 320, 322, 326`; `fs.ofs:46-49, 75-93` | lido |
| docsite | README que é symlink publica o alvo | `lib/docsite.ofs:313-314` | lido |
| docsite | negrito e itálico gravam trecho cru (links e código viram markdown literal) | `lib/docsite.ofs:97, 108` | lido |
| hmac | NUL na chave é truncado em silêncio | `hmac` | lido |
| tar | `typeflag` não validado na leitura | `tar` | lido |
| log | redação só por nome exato | `log` | lido |
| jwt | verificação de `exp` falha aberta com espaço antes do `:` | `jwt` | lido |
| json | recursão da stdlib sem limite de profundidade | `json` | lido |
| markdown | desempenho quadrático: ~40 s para 56 KB | `markdown` | medido |
| toml | aspas simples truncadas em silêncio | `toml` | lido |
| multipart | nome de arquivo sem sanitização; cabeçalhos sem linha em branco aceitos | `multipart` | lido |
| websocket | servidor sequencial sem prazo por conexão | `websocket` | lido |
| ratelimit | recarga fracionada perde o resto mesmo após 0.1.1 | `ratelimit` | simulado |
| http-cliente | (ver acima) | | |
| static | ETag calculado sobre arquivo inteiro enquanto corpo é truncado | `static` | lido |
| glob | `glob_list` corta prefixo por contagem de bytes | `glob.ofs:56-62` | não verificado |

## Baixa (resumo)

- **Código morto / limpeza:** `slug.ofs:65-67` (ramo inalcançável); `uuid` sem README de uso; `slug` README "Sem dependências" (usa `attach {utf8}`).
- **Desempenho:** `hex_encode` concatena por byte (quadrático, não medido); `deflate.ofs:144-148` zera 65536 stones por compressão; `docsite` quadrático em README grande; `env` chama `substr` por caractere.
- **Documentação defasada:** ADR `compressao` diz "nenhum código implementado"; ADR `redis` cita caminhos antigos; ADR `env` diz que `ini` está fora do registro (`registry.json:737` tem); ADR `random` tem frase truncada; `docsite` diz "sem alteração" mas diverge de `md2html.ofs`.
- **Testes:** `docsite` depende do texto dos READMEs de outros pacotes; `ofsweb` `test_bugs.ofs` já é regressão; `processo` valida só `ok==false`; `redis` testes negativos não confirmam que a conexão abriu; `glob` usa nome fixo `glob-test` (colide em execução paralela).
- **Entrada inválida:** `redis_conectar` não valida porta nem host; `glob` trata `null` como vazio; `cli` não reporta opção desconhecida.
- **Segurança de contrato:** `hex_get8/put8` e funções de `compressao` aceitam ponteiro cru; `random` deixa buffer de entropia sem zerar; `redis` senha em texto puro e copiada no heap.
- **Outros:** `env` BOM UTF-8 falha com -1; `ofsweb` `Content-Length` com espaço final vira 400; `ofsweb` `reason()` não conhece 307/308/410/etc.; `compressao` FHCRC não é conferido; `compressao` estado global do CRC.

## Ideias de evolução (por pacote, dentro do próprio pacote)

- **cli:** `cli_todos`, `cli_desconhecidas`, `cli_subcomando`, opção com valor separado (exige 0.2.0).
- **compressao:** encoder dinâmico (decoder já existe); cadeia de hash e nível; multi-membro gzip; verificação de FHCRC; streaming.
- **env:** `env_inteiro`/`env_bool`; `env_obrigatorias`; `env_chaves`; escrita de `.env.example`.
- **glob:** escape com barra invertida; classes `[abc]`; alternativas `{a,b}`; memoização para o `**`; `?` por codepoint via `utf8.ofs`.
- **hex:** `hex_decode_cap`; `hex_encode_upper`; `hex_is_valid`.
- **ofsweb:** rota com curinga; middleware em cadeia; ETag/Range em estáticos; TTL e regeneração de sessão; `reason()` completo.
- **processo:** parâmetro de stdin (já existe em `process.run`); correção do deadlock via arquivo temporário.
- **random:** `secure_int(lo, hi)`; `secure_raw(n)`; `token_alfanumerico(n)`.
- **redis:** `redis_reconectar` com reemissão de AUTH/SELECT; `redis_ok(r)`; MGET, HSET/HGET, LPUSH/RPOP, SETEX, TTL, PING; pipelining.
- **uuid:** `uuid_versao`, `uuid_ms`, `uuid_nil`, `uuid_max`; v7 monotônico; normalização para minúsculas.
- **docsite:** metadados do `ofs.claim` no índice; reescrita de links relativos; geração atômica com `fs.rename`; listas com `*`/`+`; citações e tabelas.

## Novas bibliotecas (ver `docs/IDEIAS-BIBLIOTECAS.md`)

Recomendadas: `colecoes`, `cookies-assinados`, `senha`, `fila-trabalhos`, `maquina-estados`, `eventos`, `decimal`, `bench`, `mqtt`, `etl`.

## Não verificado

- Suítes completas de todos os pacotes não foram rodadas; a análise foi de leitura, salvo onde indicado.
- Comportamento real de `fs.walk`, `getenv` ausente, `ofs_str_char_at` fora de faixa e `ofs_alloc` em falha.
- Issue `Samwns/Obsidian-Fault-Script#3` e autorização de `compressao` fora dos repositórios locais.
- Comportamento em Windows (`random`, `chrono`).
