# markdown

Converte um subconjunto de Markdown para HTML, sem dependências. Escopo deliberadamente pequeno.

- Código: `lib/`. Entrada: `lib/markdown.ofs`, função `markdown_html(src) -> obsidian`.
- Testes: `bash pacotes/markdown/tests/run.sh`.
- Estado: beta, versão 0.1.0.

## Suportado

- Títulos `#` a `######` (linha com `#` seguido de espaço).
- Parágrafos (linhas consecutivas viram um `<p>` com quebras de linha; linha vazia separa).
- Listas não ordenadas (`- item`) e ordenadas (`1. item`). Trocar de tipo abre outra lista.
- Bloco de código com cerca ` ``` `. O conteúdo é só escapado, nunca interpretado. A linha de abertura é ignorada (sem info string).
- Código inline com crase `` `x` ``.
- Ênfase `**negrito**` e `*itálico*`.
- Imagens `![alt](src)`: viram `<img src alt>`; `src` segue a mesma regra de link (http, https ou caminho relativo; outro esquema sai como texto). O `alt` é escapado e não tem formatação.
- Links `[texto](url)`, com `url` começando por `http://`, `https://` (sem diferenciar maiúsculas) ou caminho relativo. `//host` (protocolo relativo) não é aceito e sai como texto.
- Cerca sem fechamento: o bloco de código vai até o fim do documento (tudo depois da abertura vira código, sem interpretação). Não há erro nem aviso; quem escreve a fonte deve fechar a cerca.

Todo texto passa por escape (`&`, `<`, `>`, `"`, `'`) antes de qualquer marcação. Link com esquema
não permitido (`javascript:`, `data:`, `ftp:` etc.) ou com espaço/caractere de controle na URL sai como
texto simples, com o trecho `[texto](url)` escapado e literal.

## Não suportado

- Links de referência `[x][ref]`, autolinks `<http://...>` e links com título `[a](url "título")`.
- Cabeçalhos setext (sublinhados com `===` ou `---`).
- Listas aninhadas, indentação de itens, itens com parágrafos múltiplos e listas "soltas".
- Citações `>`, regras horizontais, tabelas, HTML bruto (sempre escapado como texto), footnotes, task lists.
- Ênfase com `_` ou `__`, negrito-itálico `***x***` e escapes com `\`.
- Blocos indentados por 4 espaços (viram parágrafo).
- Info string da cerca (ex.: ` ```python `) é descartada, sem destaque de sintaxe.
- Quebra de linha: `\n` dentro do parágrafo vira apenas `\n` no HTML, não `<br>`.
- Asteriscos e crases sem par de fechamento são texto. O emparelhamento é o primeiro fechamento encontrado, sem regra de delimitador do CommonMark.
- Não há conformidade com a especificação CommonMark; a saída é para o subconjunto acima.

## Origem do escape HTML

A função `md_html_esc` em `lib/markdown.ofs` é uma reimplementação de `tpl_html_esc`, de
`pacotes/templates/lib/templates.ofs` (mesmo repositório, Apache 2.0). Foi copiada para não depender do
pacote `templates`. Aquele arquivo indica origem no motor de templates do ofsweb.

Licença: Apache 2.0 (`LICENSE`).

## Desempenho

Compilado (`ofs build`), 53 KB levam menos de 0,1 s. Com `ofs run` o mesmo texto leva segundos, porque o runtime interpretado copia textos grandes a cada chamada de função.
