# datas

Parser e formatação de datas ISO 8601 (`AAAA-MM-DD`, com hora `HH:MM:SS` e `Z` opcionais), com validação do calendário e ano bissexto.

- Código: `lib/`. Entrada: `lib/datas.ofs`.
- Testes: `bash pacotes/datas/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-datas-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

Limites: offsets como `+03:00`, segundo bissexto (`60`) e ano `0000` são erro. Ver `shortcut` em `lib/datas.ofs`.
