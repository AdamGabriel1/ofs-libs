# templates

Substituição de {{campos}} em texto, com escape HTML por padrão.

- Código: `lib/`. Entrada: `lib/templates.ofs`.
- Testes: `bash pacotes/templates/tests/run.sh`.
- Estado: pronto no repositório, ainda não publicado no registro do Quarry.

## Uso

`tpl_render` escapa valores para HTML; `tpl_render_bruto` não escapa. Origem: motor de templates do ofsweb.

## Limites

Sem laços nem condicionais dentro do template.

Licença: Apache 2.0 (`LICENSE`).
