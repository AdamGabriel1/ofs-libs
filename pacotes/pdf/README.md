# pdf

Geração de PDF (subconjunto do PDF 1.4, ISO 32000-1): páginas, texto, linhas e
retângulos, com fontes padrão e metadados. Em OFS puro, sem dependências.

O arquivo sai montado com objetos numerados, tabela `xref` com offsets corretos,
`trailer` com `/Size` e `/Root`, e `startxref`. A suíte valida o resultado com
`qpdf --check`, `pdfinfo` e `gs` quando instalados no ambiente (e registra PASS/FAIL
de cada um); os testes internos conferem também que cada entrada do `xref` aponta
exatamente para o objeto prometido.

## Uso

```ofs
attach {F:caminho/para/pdf/lib/pdf.ofs}
attach {fs}

forge op: PdfOpcoes;
op.titulo = "Relatório Mensal";
op.autor = "equipe";
forge doc: PdfDoc = pdf_criar(op);

pdf_adicionar_pagina(doc, pdf_A4_LARGURA(), pdf_A4_ALTURA());

forge et: PdfEstiloTexto = pdf_estilo_texto(12, false, 0);      // 12 pt, preto
pdf_texto(doc, 72, 770, "Ação e café", et);                      // WinAnsi ok
pdf_texto(doc, 72, 740, "título em negrito", pdf_estilo_texto(14, true, 0));

forge ef: PdfEstiloFigura = pdf_estilo_figura(false, 0, 500);    // contorno, traco 0.5 pt
pdf_retangulo(doc, 72, 400, 200, 100, ef);
pdf_linha(doc, 72, 350, 500, 350, ef);

forge bytes: obsidian = pdf_gerar(doc);
fs.write("relatorio.pdf", bytes);
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `pdf_criar(opcoes)` | `PdfOpcoes` (título/autor/assunto/criador) | `PdfDoc` |
| `pdf_adicionar_pagina(doc, largura, altura)` | pontos | índice da página, ou `-1` |
| `pdf_estilo_texto(tamanho, negrito, cinza)` | pt, bool, 0..1000 | `PdfEstiloTexto` |
| `pdf_estilo_figura(preencher, cinza, espessura)` | bool, 0..1000, 1..1000 | `PdfEstiloFigura` |
| `pdf_texto(doc, x, y, conteudo, estilo)` | posição em pontos | `bool` |
| `pdf_linha(doc, x1, y1, x2, y2, estilo)` | pontos | `bool` |
| `pdf_retangulo(doc, x, y, largura, altura, estilo)` | pontos | `bool` |
| `pdf_gerar(doc)` | — | PDF completo em `obsidian`, `""` + erro |
| `pdf_ultimo_erro()` | — | mensagem do último erro |
| `pdf_A4_LARGURA/ALTURA`, `pdf_CARTA_LARGURA/ALTURA` | — | 595/842, 612/792 |

Toda operação que falha devolve `false` (ou `-1`/`""`), define a mensagem de
`pdf_ultimo_erro()` e **não altera o documento**.

## Texto, escape e acentos

- Strings de texto do conteúdo seguem a codificação **WinAnsi** das fontes padrão
  (Latin-1 + os extras 0x80-0x9F): `Ação e café` funcionam. Caractere fora do
  WinAnsi (por exemplo japonês) é recusado com erro citando posição e code point.
- `(`, `)` e `\` são escapados; controles saem como `\n \r \t \b \f` ou octal.
- `/Title`, `/Author`, `/Subject` e `/Creator` vão como **UTF-16BE em hex string**
  (`<FEFF...>`): acentos e qualquer BMP chegam sem perda ao leitor de PDF.

## Testes

```
bash pacotes/pdf/tests/run.sh
```

59 checagens internas (estrutura, xref entrada a entrada, escapes, WinAnsi,
UTF-16, erros) + conferência externa do arquivo gravado com `qpdf --check`,
`pdfinfo` (1 página, MediaBox A4) e `gs`. Ferramenta ausente: a conferência é
pulada com aviso, e o resultado está no log da suíte.

## O que não faz

- **Não lê PDF** — só gera. Sem extração de texto, merge, split.
- Sem formulário, assinatura digital, OCR, edição de PDF existente.
- Sem imagens, fontes embutidas, streams comprimidos (FlateDecode) nem conteúdo
  binário: o PDF gerado é todo texto (por isso, sem byte 0 — `obsidian` não o
  guarda; ISO 32000-1 não exige binário para esse subconjunto).
- Sem rotação de página, cores RGB/CMYK (só escala de cinza), nem XObject.
- Texto limitado ao WinAnsi/Helvetica; medir largura de texto (pra quebrar linha)
  não faz parte: `pdf_texto` escreve a string como está.
- Coordenadas em pontos inteiros; sem unidades flutuantes.

## Dependências

Nenhuma. A proposta original listava `binario`, mas o PDF deste escopo é montado
como texto (offsets contados em bytes com `ofs_str_len`, números como decimais
ASCII): não há buffer cruo com u16/u32 para empacotar, então declarar a dependência
não traria nada. Ver `docs/adr/0001-escopo-e-representacao.md`.

## Referência

ISO 32000-1 (PDF 1.7, compatível com o subconjunto 1.4 aqui emitido); PDF
references 1.4 para fontes padrão e WinAnsiEncoding.
