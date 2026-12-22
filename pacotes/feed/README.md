# feed

Lê e escreve RSS 2.0 e Atom 1.0 usando a mesma estrutura para os dois. Aceita CDATA e as variações de data mais comuns.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {feed}`.

```ofs
attach {F:../lib/feed.ofs}

core main() {
    forge f: Feed = feed_novo("Meu blog", "https://exemplo.com/", "Textos sobre OFS");
    ofs_array_push(f.itens, feed_item("Primeiro texto", "https://exemplo.com/1", 1700000000));
    forge lido: Feed = feed_ler(feed_atom(f));
    if (!lido.ok) { echo(lido.erro); return; }
    cycle (i in lido.itens) { echo(i.titulo + " " + i.link + " " + i.data); }
}
```

## API

| Função | O que faz |
|---|---|
| `feed_novo(titulo: obsidian, link: obsidian, descricao: obsidian) -> Feed` | Feed vazio para preencher e escrever. |
| `feed_item(titulo: obsidian, link: obsidian, data: stone) -> FeedItem` | Item com os campos principais; `id` comeca igual ao link. Preencha `resumo` e `autor` se quiser. |
| `feed_le_rfc822(t: obsidian) -> stone` | Data RFC 822 usada no RSS ("Tue, 14 Nov 2023 22:13:20 +0000") em segundos, ou 0 se invalida. |
| `feed_ler(texto: obsidian) -> Feed` | Le RSS 2.0 ou Atom 1.0. `formato` diz qual foi. ok=false se o XML for invalido ou a raiz for outra. Resumos podem conter HTML de terceiros: limpe antes de exibir (html-sanitizar). |
| `feed_rss(f: Feed) -> obsidian` | Escreve em RSS 2.0. |
| `feed_atom(f: Feed) -> obsidian` | Escreve em Atom 1.0. O id do feed e o link; `atualizado` zerado vira a data do item mais novo. |

Tipos:

```ofs
monolith FeedItem { id: obsidian  titulo: obsidian  link: obsidian  resumo: obsidian  autor: obsidian  data: stone }
monolith Feed { ok: bool  erro: obsidian  formato: obsidian  titulo: obsidian  link: obsidian  descricao: obsidian  autor: obsidian  atualizado: stone  itens: Array<FeedItem> }
```

## Limites

- Não baixa feeds. RSS 1.0 (RDF), anexos (`enclosure`) e extensões como podcast são ignorados.
- No Atom, conteúdo XHTML com tags aninhadas vira só o texto.
- O resumo pode trazer HTML de terceiros. Limpe com `html-sanitizar` antes de mostrar.

## Testes

```bash
bash pacotes/feed/tests/run.sh
```

## Dependências

Pacotes: `xml`.
