# opml

Lê e escreve OPML, para importar e exportar assinaturas de um leitor de feeds.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {opml}`.

```ofs
attach {F:../lib/opml.ofs}

core main() {
    forge o: Opml = opml_novo("Assinaturas");
    forge tec: stone = opml_pasta(o, "Tecnologia");
    opml_feed(o, "Blog", "https://exemplo.com/feed.xml", "https://exemplo.com", tec);
    forge texto: obsidian = opml_escreve(o);

    forge lido: Opml = opml_le(texto);
    forge i: OpmlItem = lido.itens[1];
    echo(opml_caminho(lido, 1), " > ", i.texto, " ", i.url);    // Tecnologia > Blog https://exemplo.com/feed.xml
}
```

## API

| Função | O que faz |
|---|---|
| `opml_novo(titulo: obsidian) -> Opml` | Lista vazia. |
| `opml_pasta(o: Opml, nome: obsidian, dentro_de: stone = -1) -> stone` | Acrescenta uma pasta e devolve a posicao dela, para usar em opml_feed. |
| `opml_feed(o: Opml, nome: obsidian, url: obsidian, site: obsidian = "", pasta: stone = -1) -> stone` | Acrescenta um feed. `site` e a pagina que uma pessoa abre; `pasta` e a posicao da pasta, ou -1. |
| `opml_le(texto: obsidian) -> Opml` | Le o texto de um arquivo OPML 1.0 ou 2.0. As url vem de fora: confira antes de abrir. |
| `opml_caminho(o: Opml, i: stone) -> obsidian` | Caminho das pastas de um item: "Noticias/Brasil", ou "" se estiver na raiz. |
| `opml_escreve(o: Opml) -> obsidian` | O texto do arquivo OPML 2.0. |

Tipos:

```ofs
monolith OpmlItem { texto: obsidian  url: obsidian  site: obsidian  pasta: stone }
monolith Opml { ok: bool  erro: obsidian  titulo: obsidian  itens: Array<OpmlItem> }
```

## Limites

- Usa o pacote `xml`, que não aceita CDATA, DTD nem entidades numéricas como `&#39;`.
- Só guarda `text`, `title`, `xmlUrl` e `htmlUrl`.

## Testes

```bash
bash pacotes/opml/tests/run.sh
```

## Dependências

- `xml`
