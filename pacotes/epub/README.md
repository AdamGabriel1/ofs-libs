# epub

Gera livros EPUB 3 a partir de capítulos em Markdown ou XHTML, com sumário.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {epub}`.

```ofs
attach {F:../lib/epub.ofs}

core main() {
    forge e: Epub = epub_novo("Meu livro", "Ana Souza");
    epub_capitulo(e, "Capítulo 1", "Era **uma vez** um começo.");
    epub_capitulo(e, "Capítulo 2", "E este é o fim.");
    echo(epub_salva(e, "/tmp/livro-exemplo.epub"));    // true
}
```

## API

| Função | O que faz |
|---|---|
| `epub_novo(titulo: obsidian, autor: obsidian, idioma: obsidian = "pt-BR", id: obsidian = "") -> Epub` | Livro sem capitulos. `id` identifica o livro nas bibliotecas: passe o ISBN ("urn:isbn:978...") ou deixe vazio para sortear um. Guarde o mesmo id ao lancar uma versao corrigida. |
| `epub_capitulo_xhtml(e: Epub, titulo: obsidian, corpo: obsidian) -> obsidian` | Acrescenta um capitulo em XHTML, sem <html> nem <body>. Devolve "" ou o erro: um capitulo malformado faria o leitor recusar o livro. |
| `epub_capitulo(e: Epub, titulo: obsidian, md: obsidian) -> obsidian` | Acrescenta um capitulo em Markdown; o titulo entra antes do texto. Imagens saem, porque o livro nao as carrega. Devolve "" ou o erro. |
| `epub_salva(e: Epub, caminho: obsidian, modificado: stone = -1) -> bool` | Grava o livro. `modificado` e o instante da edicao em segundos; -1 usa agora. false se nao der para gravar. |

Tipos:

```ofs
monolith EpubCap { titulo: obsidian  corpo: obsidian }
monolith Epub { titulo: obsidian  autor: obsidian  idioma: obsidian  id: obsidian  capitulos: Array<EpubCap> }
```

## Limites

- Sem imagens, capa ou folha de estilo.
- Sem o sumário do EPUB 2 (`toc.ncx`), que leitores muito antigos pedem.
- A API de Markdown é a do pacote `markdown`.
- Uma gravação por vez, porque o módulo `zip` tem estado global.
- Não foi validado com o `epubcheck`.

## Testes

```bash
bash pacotes/epub/tests/run.sh
```

## Dependências

- `markdown`
- `xml`
