# Changelog

## 0.1.1 — 2026-12-25

- Arquivos binários são lidos inteiros: o corpo guarda os bytes NUL e o campo novo `tamanho` diz quantos bytes enviar.
- O arquivo é lido uma vez só, e o ETag é calculado sobre os mesmos bytes do corpo.

## 0.1.0

- Primeira versao: `static.resolve(dir, rel, if_none_match)` devolve `StaticResp` (status, mime, etag, cache, body).
- Content-Type por extensao (`static.mime_of`), `application/octet-stream` para extensoes desconhecidas.
- ETag pelo SHA-256 do conteudo, `304` quando `If-None-Match` coincide, `Cache-Control: no-cache`.
- `..` em segmento responde 400; segmento iniciado por `.` e arquivo ausente, diretorio ou acima de 16 MiB responde 404.
