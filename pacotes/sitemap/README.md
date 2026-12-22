# sitemap

Gera `sitemap.xml` e índices de sitemaps no protocolo sitemaps.org, recusando URLs, datas e quantidades fora da regra.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {sitemap}`.

```ofs
attach {F:../lib/sitemap.ofs}

core main() {
    forge inicio: SitemapUrl = sitemap_url("https://exemplo.com/");
    inicio.modificado = "2026-01-31";
    inicio.prioridade = 10;
    forge r: SitemapRes = sitemap_gera([inicio, sitemap_url("https://exemplo.com/sobre")]);
    if (r.ok) { echo(r.xml); } else { echo(r.erro); }
}
```

## API

| Função | O que faz |
|---|---|
| `sitemap_url(url: obsidian) -> SitemapUrl` | Entrada so com a URL. Preencha os outros campos se quiser: `modificado` (data ISO), `frequencia` (daily, weekly...) e `prioridade` (0 a 10, em decimos; -1 = nao escreve). |
| `sitemap_gera(urls: Array<SitemapUrl>) -> SitemapRes` | Conteudo de um sitemap.xml com as URLs dadas. ok=false se alguma for invalida, ou se passar de 50000 URLs ou 50 MB. |
| `sitemap_indice(sitemaps: Array<SitemapUrl>) -> SitemapRes` | Indice que aponta para varios sitemaps. Usa so `url` e `modificado` de cada entrada. |

Tipos:

```ofs
monolith SitemapUrl { url: obsidian  modificado: obsidian  frequencia: obsidian  prioridade: stone }
monolith SitemapRes { ok: bool  erro: obsidian  xml: obsidian }
```

## Limites

- Não lê sitemaps nem codifica URLs: passe endereços já com `%XX`.

## Testes

```bash
bash pacotes/sitemap/tests/run.sh
```

## Dependências

Pacotes: `datas`, `xml`.
