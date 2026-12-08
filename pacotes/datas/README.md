# datas

Parser e formatação de datas ISO 8601 (`AAAA-MM-DD`, com hora `HH:MM:SS` e `Z` opcionais), com validação do calendário e ano bissexto.

- Código: `lib/`. Entrada: `lib/datas.ofs`.
- Testes: `bash pacotes/datas/tests/run.sh`.
- Estado: pronto e testado, **ainda não publicado** no Quarry (ver `catalogo/nao-registrados.json`).
- Licença: Apache 2.0 (`LICENSE`).

Limites: offsets como `+03:00` e segundo bissexto (`60`) são erro. Ver `shortcut` em `lib/datas.ofs`.
