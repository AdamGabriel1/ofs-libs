# Changelog

## 0.1.0

- Primeira versão: `pdf_criar`, `pdf_adicionar_pagina`, `pdf_estilo_texto`,
  `pdf_estilo_figura`, `pdf_texto`, `pdf_linha`, `pdf_retangulo`, `pdf_gerar`,
  `pdf_ultimo_erro` e as constantes A4/carta.
- Subconjunto PDF 1.4: catálogo, árvore de páginas, fontes Helvetica e
  Helvetica-Bold (WinAnsiEncoding), streams de conteúdo, `/Info` com strings
  UTF-16BE em hex, `xref` com offsets corretos e `startxref`.
- Testes em `tests/test_pdf.ofs` (59 checagens) + conferência externa com
  `qpdf --check`, `pdfinfo` e `gs` no `tests/run.sh`.
