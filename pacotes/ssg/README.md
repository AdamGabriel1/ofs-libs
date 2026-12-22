# ssg

Gera um site estático a partir de arquivos Markdown: modelos HTML, lista por data, etiquetas, arquivos estáticos, `feed.xml` e `sitemap.xml`. É biblioteca e programa: `ofs run pacotes/ssg/ssg.ofs -- meusite publico --titulo="Meu site"`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ssg}`.

```ofs
attach {F:../lib/ssg.ofs}

core main() {
    forge d: obsidian = fs.temp_dir("site");
    fs.mkdir_all(d + "/conteudo");
    fs.write(d + "/conteudo/ola.md", "---\ntitulo: Olá\ndata: 2024-05-01\n---\nMeu **primeiro** texto.\n");
    forge r: SsgRes = ssg_gera(d, d + "/publico", ssg_config("Meu blog", "https://exemplo.com"));
    if (!r.ok) { echo(r.erro); return; }
    echo(fs.exists(d + "/publico/ola/index.html"));      // true
    echo(fs.exists(d + "/publico/feed.xml"));            // true
    fs.remove_all(d);
}
```

## API

| Função | O que faz |
|---|---|
| `ssg_config(titulo: obsidian, url: obsidian = "", descricao: obsidian = "", rascunhos: bool = false) -> SsgConfig` | Configuracao. `url` e o endereco publico, como "https://exemplo.com/blog"; sem ela nao ha feed nem sitemap, e os enderecos comecam na raiz. |
| `ssg_caminho(rel: obsidian) -> obsidian` | "blog/Meu Texto.md" vira "blog/meu-texto/"; "index.md" vira ""; "blog/index.md" vira "blog/". |
| `ssg_gera(origem: obsidian, saida: obsidian, c: SsgConfig) -> SsgRes` | Gera o site. Para no primeiro erro, com a pagina que o causou. Nao apaga da saida paginas de uma geracao anterior. |

Tipos:

```ofs
monolith SsgConfig { titulo: obsidian  descricao: obsidian  url: obsidian  rascunhos: bool }
monolith SsgPagina { origem: obsidian  caminho: obsidian  titulo: obsidian  descricao: obsidian  data: obsidian  modelo: obsidian  tags: Array<obsidian>  html: obsidian }
monolith SsgRes { ok: bool  erro: obsidian  paginas: Array<SsgPagina>  escritos: stone }
```

## Notas

- Nos modelos, use `{{titulo}}`, `{{site}}`, `{{descricao}}`, `{{data}}`, `{{base}}`, `{{info}}` e `{{conteudo}}`. O modelo `pagina.html` serve para as páginas e `lista.html` para as listas.

## Limites

- Não apaga da saída o que sobrou de uma geração anterior: comece com uma pasta vazia ao publicar. Refaz o site inteiro a cada vez, sem servidor local.
- Valem os limites do pacote `markdown`. O pacote `yaml`, usado pelo `frontmatter`, precisa estar instalado em `~/.ofs/libs`.

## Testes

```bash
bash pacotes/ssg/tests/run.sh
```

## Dependências

Pacotes: `feed`, `frontmatter`, `markdown`, `sitemap`, `slug`, `templates`.
