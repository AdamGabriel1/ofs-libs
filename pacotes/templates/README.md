# templates

Substituição de {{campos}} em texto, com escape HTML por padrão.

- Código: `lib/`. Entrada: `lib/templates.ofs`.
- Testes: `bash pacotes/templates/tests/run.sh`.
- Estado: publicado no registro do Quarry (beta).

## Uso

```
forge chaves: Array<obsidian> = ["nome", "cor"];
forge valores: Array<obsidian> = ["Ana", "azul"];
tpl_render("Oi {{nome}}, cor {{cor}}.", chaves, valores);   // "Oi Ana, cor azul."
```

`tpl_render` escapa valores para HTML; `tpl_render_bruto` não escapa. Chaves e valores são arrays paralelos: chave sem valor correspondente vira vazio. Origem: motor de templates do ofsweb.

## Limites

Sem laços nem condicionais dentro do template.

Licença: Apache 2.0 (`LICENSE`).
