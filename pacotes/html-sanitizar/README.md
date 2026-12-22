# html-sanitizar

Limpa HTML escrito por terceiros. Só passam as tags, atributos e esquemas de URL da política; todo o resto sai, e a saída é remontada do zero com escape.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {html_sanitizar}`.

```ofs
attach {F:../lib/html_sanitizar.ofs}

core main() {
    forge comentario: obsidian = "<p onclick=\"x()\">Oi <b>gente</b><script>roubar()</script> <a href=\"javascript:x\">clique</a>";
    echo(html_sanitiza(comentario, html_politica()));
    echo(html_so_texto(comentario));            // Oi gente clique
    echo(html_escapa("1 < 2"));                 // 1 &lt; 2
}
```

## API

| Função | O que faz |
|---|---|
| `html_politica() -> HtmlPolitica` | Politica para texto formatado: paragrafos, titulos, listas, tabelas, enfase, codigo, links e imagens; URLs http, https e mailto; links com rel="nofollow noopener noreferrer". |
| `html_escapa(s: obsidian) -> obsidian` | Texto puro para dentro de HTML: escapa < > & " ' e crase. Entidade ja escrita no texto tambem e escapada. |
| `html_sanitiza(s: obsidian, p: HtmlPolitica) -> obsidian` | HTML seguro segundo a politica: tags fora da lista saem (o texto fica), conteudo de script/style e afins some, tags abertas sao fechadas. |
| `html_so_texto(s: obsidian) -> obsidian` | So o texto, sem nenhuma tag, pronto para por dentro de HTML (continua escapado). |

Tipos:

```ofs
monolith HtmlPolitica { tags: Array<obsidian>  atributos: Array<obsidian>  esquemas: Array<obsidian>  nofollow: bool }
```

## Notas

- `script`, `style`, `svg`, `math`, `iframe`, formulários, atributos `on*`, `style`, `id`, `name` e `class` nunca passam, mesmo que a política peça.

## Limites

- Sem revisão de segurança externa. Use junto com uma Content-Security-Policy, não no lugar dela.
- A saída serve para o corpo de uma página HTML. Não a coloque dentro de `<script>`, de `<style>` ou de um atributo.
- Imagens externas continuam permitidas e podem revelar o acesso do leitor. Tire `img` da política se isso importar.

## Testes

```bash
bash pacotes/html-sanitizar/tests/run.sh
```

## Dependências

Nenhum outro pacote.
