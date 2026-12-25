# static

Modulo para OFS que resolve um arquivo de uma pasta para uma resposta HTTP: status, `Content-Type`,
`ETag` e `Cache-Control`. Nao escreve o socket; o chamador (por exemplo o ofsweb) monta a resposta.

## Uso

```ofs
attach {F:lib/static.ofs}

forge r: StaticResp = static.resolve("public/", caminho_decodificado, if_none_match);
// r.status: 200, 304 (If-None-Match igual), 400 (".."), 404 (ausente, diretorio, dotfile, acima de 16 MiB)
// r.mime, r.etag, r.cache ("no-cache"), r.body, r.tamanho
```

- `static.resolve(dir, rel, inm)`: `rel` vazio ou terminado em `/` vira `index.html`. `inm` e o
  cabecalho `If-None-Match` (`""` se ausente).
- `r.body` guarda todos os bytes do arquivo, inclusive NUL (PNG, fontes), e `r.tamanho` diz quantos sao. Para
  binarios, use `r.tamanho` no `Content-Length` e envie essa quantidade a partir do endereco de `r.body`:
  `ofs_str_len(r.body)` e a concatenacao com `+` param no primeiro NUL.
- `static.mime_of(path)`: tipo pela extensao (html, htm, css, js, json, txt, svg, png, jpg, jpeg, gif, ico, woff2);
  outras extensoes viram `application/octet-stream`.

## Regras

- Caminho deve chegar decodificado (%XX). `..` em qualquer segmento: 400.
- Segmento iniciado por `.` (`.env`, `.git/config`): 404.
- Arquivo ausente, diretorio, FIFO/socket ou maior que 16 MiB: 404, sem ler o conteudo. FIFO nao trava a requisicao.
- ETag e o SHA-256 do conteudo entre aspas. `Cache-Control` e `no-cache`.

## Limites conhecidos

- `shortcut: sem mtime no stdlib; Last-Modified nao e enviado, ETag vem do hash do conteudo. Upgrade quando o stdlib expuser mtime.`
- Symlink: o caminho do arquivo e da pasta servida passam por `realpath(3)` (via `rift`), e o arquivo so e servido se ficar dentro da pasta. Link que aponta para fora da pasta, seja arquivo ou pasta, responde 404. Link interno continua valido.
- `shortcut: a checagem e pelo caminho, nao pelo fd aberto; trocar um link entre a checagem e a leitura ainda passa (corrida). Upgrade: abrir o arquivo e conferir o fd.`
- `If-None-Match` so casa com um ETag exato: lista de ETags, `*` e `W/` nao geram 304.
- Sem opcoes de configuracao (`max-age`, pasta de indice) nesta versao.

## Testes

```bash
bash pacotes/static/tests/run.sh
```

`run.sh` cria um diretorio temporario com `pub/sub`, exporta `STATIC_TMP` e roda
`tests/test_static.ofs` pelo `suite_padrao_tests`. Decisao de escopo em `docs/adr/0001-escopo.md`.

## Licenca

Apache-2.0 (ver `LICENSE`).
