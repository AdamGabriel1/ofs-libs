# ADR 0001 — Escopo do parser multipart

Status: aceita (0.1.0)

## Contexto

O ofsweb lê o corpo por `Content-Length` (até 64 KiB) e o expõe como bytes por `body_byte`/`body_len`. `req.body` corta no primeiro NUL, então não serve para arquivos binários. Não existe parser de `multipart/form-data` em `pacotes/`.

## Decisão

1. O parser é uma biblioteca independente. Recebe o `Content-Type` (texto) e o corpo como `Array<stone>` de bytes. Não importa o ofsweb: quem chama monta o array com `body_byte`.
2. Cada parte expõe `nome`, `filename` (com `tem_filename`), `content_type` e `conteudo` em bytes. Conteúdo nunca passa por texto.
3. Limites são obrigatórios e vêm do chamador: `max_parte` (por parte) e `max_total` (soma das partes). Sem valores padrão.
4. Erros voltam em `MultipartResultado` (`ok = false`, `erro`), sem `throw`.
5. Nomes e cabeçalhos viram texto ASCII; bytes fora de 32..126 viram `?`.

## Fora do escopo (0.1.0)

- Nomes de campo e filename em UTF-8 (viram `?`).
- Parâmetros com `;` dentro de aspas (ex.: filename com ponto e vírgula).
- Partes aninhadas (`multipart/mixed`) e `Content-Transfer-Encoding`.
- Streaming: o corpo inteiro já está em memória (o ofsweb limita a 64 KiB).
- Gravar arquivos em disco.

## Consequências

Para uploads maiores que 64 KiB, o ofsweb precisa subir o limite de corpo antes; esta biblioteca não muda esse limite.
