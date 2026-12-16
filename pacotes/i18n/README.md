# i18n

Catálogo de mensagens por idioma, com interpolação `{nome}`, plural simples e formato de número.

- Código: `lib/`. Entrada: `lib/i18n.ofs`.
- Testes: `bash pacotes/i18n/tests/run.sh`.
- Estado: beta, ainda não publicado no registro.

## Uso

```
forge c: I18n = i18n_novo();
i18n_coloca(c, "pt-BR", "ola", "Oi {nome}");
i18n_coloca(c, "pt-BR", "arq.um", "{n} arquivo");
i18n_coloca(c, "pt-BR", "arq.outro", "{n} arquivos");
i18n_separadores(c, "pt-BR", ".", ",");
forge nomes: Array<obsidian> = ["nome"];
forge valores: Array<obsidian> = ["Ana"];
i18n_msg(c, "pt-BR", "en", "ola", nomes, valores);        // "Oi Ana"
forge vazio: Array<obsidian> = [];
i18n_plural(c, "pt-BR", "en", "arq", 2, vazio, vazio);    // "2 arquivos"
i18n_numero(c, "pt-BR", "en", "1234.5");                  // "1.234,5"
```

- `i18n_msg`: idioma pedido, depois o padrão informado; se nenhum tiver a chave, devolve a própria chave.
- `i18n_plural`: usa `chave.um` quando `n == 1` e `chave.outro` nos demais. `{n}` é preenchido sozinho.
- `i18n_numero`: recebe texto com ponto decimal (`"1234.5"`) e aplica os separadores do idioma. Sinal `-` é aceito.
- `i18n_separadores`: grava os separadores como chaves reservadas `_milhar` e `_decimal`. Não use chaves começando com `_`.
- Parâmetro sem valor fica literal (`{nome}`), para o erro aparecer no texto.

## Limites

Busca linear: adequado a algumas centenas de entradas. Números são texto; não há conversão de float nem arredondamento.

Licença: Apache 2.0 (`LICENSE`).
