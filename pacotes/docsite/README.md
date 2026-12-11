# docsite

Gera um site estatico de documentacao a partir dos `README.md` dos pacotes: uma pagina de indice e uma pagina por pacote.

- Uso: `ofs run docsite.ofs -- <pasta_pacotes> <pasta_saida>`
- Indice: nome do pacote (`ofs.claim`, se existir, senao nome da pasta) e primeira linha de texto do README que nao seja titulo.
- Conversor Markdown: funcoes `md_*` copiadas de `ofs-language/samples/site_exemplo/md2html.ofs`; esquemas `javascript:`, `data:` e `vbscript:` sao bloqueados.
- Testes: `ofs run tests/test_docsite.ofs -- <pasta_temporaria>`.
- Pacote instalado: o `ofs.claim` inclui só `lib`. O CLI `docsite.ofs` não vai no pacote instalado; use-o pelo repositório (`pacotes/docsite/docsite.ofs`).
