# cache-http

Interpreta `Cache-Control`, `Expires`, `ETag` e `Last-Modified` e calcula
validade de resposta (RFC 9111). Função pura de texto: não armazena nada, não
é proxy.

Depende de `datas` (ofs-libs) para validação de calendário (bissexto e dias
por mês) na conversão de data HTTP.

## Uso

```ofs
attach {F:caminho/para/cache-http/lib/cache_http.ofs}

forge cc: CacheControle = chc_parsear_controle("max-age=3600, must-revalidate");

forge cab: obsidian = "Cache-Control: max-age=60\r\nETag: \"abc123\"\r\nLast-Modified: Sun, 06 Nov 1994 08:49:37 GMT";
if (chc_pode_armazenar(200, cab)) { /* guarda */ }

forge r: CacheResposta;
r.status = 200; r.cabecalhos = cab; r.recebida_em = agora - 30;
if (chc_expirada(r, agora)) { /* revalida */ }

forge v: CacheValidadores = chc_validadores(cab);
forge cond: obsidian = chc_revalidacao(v.etag, v.ultima_mod);
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `chc_parsear_controle(header)` | valor de `Cache-Control` | `CacheControle` |
| `chc_pode_armazenar(status, cabecalhos)` | status + bloco de headers | `bool` |
| `chc_expirada(resposta, agora)` | `CacheResposta` + epoch | `bool` |
| `chc_validadores(cabecalhos)` | bloco de headers | `CacheValidadores` |
| `chc_revalidacao(etag, modificado)` | validadores | headers condicionais |
| `chc_para_epoch(data)` | data HTTP IMF-fixdate | segundos, ou `-1` |

Cabecalhos entram como bloco de texto com linhas `Nome: valor` (CRLF ou LF);
nomes e diretivas em caixa livre.

## Regras implementadas

- `chc_pode_armazenar` (RFC 9111 §3): `no-store` recusa; status precisa estar
  na lista armazenável por padrão (200, 203, 204, 206, 300, 301, 404, 405,
  410, 414, 501); `Authorization` presente exige `public`, `s-maxage` ou
  `max-age > 0`.
- `chc_expirada` (§4.2): `no-cache` precisa revalidar sempre (devolve true);
  `max-age` precede `Expires`; no limite exato idade = vida a resposta já
  está velha; sem frescor nenhum, conservador: velha.
- `chc_para_epoch`: forma fixa `Sun, 06 Nov 1994 08:49:37 GMT` — dia, mês por
  nome, ano de 4 dígitos, hora e GMT obrigatórios; calendário conferido
  (29 de fevereiro em não bissexto recusa). O dia da semana não é conferido.
- `chc_parsear_controle`: diretiva com valor inválido (`max-age=x`, negativo)
  devolve `ok=false` com erro; desconhecidas são ignoradas; valor citado
  (`no-cache="campo"`) vale como presente.

## Testes

```
bash pacotes/cache-http/tests/run.sh
```

60 checagens: parse das diretivas (inclusive `s-maxage`, `immutable`,
caixa alta, valor citado, lixo), todos os 11 status armazenáveis e os não
armazenáveis, `Authorization` com e sem liberação, datas HTTP (época zero,
bissexto, 1994 do RFC, fim de 1999 — valores conferidos com `email.utils`),
`max-age` vs `Expires`, validadores e revalidação.

## O que não faz

- **Não armazena nada e não é proxy** — só decide.
- Sem `Age`/`Date` no cálculo de idade: idade = agora − recebida_em.
- Sem heurística de frescor (Last-Modified × 10%), sem `Vary`, sem `stale-`
  extensions, sem `s-maxage` como idade de cache compartilhado.
- Sem streaming, sem invalidação de chave, sem 304 parcial (só os headers
  condicionais prontos).
- Cache-Control de REQUEST não é interpretado (só de resposta).

## Dependências

- `datas` ^0.1.0 (ofs-libs) — `datas_valida` na checagem de calendário da data
  HTTP. O resto (dias desde a época) é o algoritmo civil de Howard Hinnant,
  próprio do pacote.
