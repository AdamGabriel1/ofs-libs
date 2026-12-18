# ADR 0001: escopo, representação e por que não depender de binario

## Status

Aceito.

## Contexto

A proposta original pedia um gerador de PDF com dependência em `binario`. Antes de
implementar, verificamos como o OFS representa strings e bytes:

- `obsidian` é texto terminado em NUL: não guarda byte 0, mas **guarda bytes
  >= 128 crus** (confirmado em teste: o literal `"\xE9"` gera um único byte
  0xE9, e concatenação e `ofs_str_len` o tratam por byte).
- `ofs_str_len` conta bytes, então serve de contador de offsets de um arquivo
  montado por concatenação.

## Decisão

- O PDF é montado como `obsidian` por concatenação, contando offsets com
  `ofs_str_len`. Um byte qualquer (1..255) é produzido por uma tabela constante
  de 255 bytes (`ofs_str_substr(_PDF_BYTES, b-1, 1)`); o byte 0 nunca aparece
  porque o subconjunto não tem conteúdo binário.
- Por isso **`binario` não é dependência**: não há buffer cruo com u16/u32 a
  empacotar. Declarar dependência sem uso seria ruído no `ofs.claim`.
- Texto do conteúdo em WinAnsi (Latin-1 + extras 0x80-0x9F); caracteres fora
  disso são recusados com posição e code point no erro — sem silêncio.
- `/Info` em UTF-16BE hex string (`<FEFF...>`), ASCII puro no arquivo: acentos
  do título sobrevivem a qualquer leitor sem precisar de bytes crus.
- Cinza e espessura em milésimos (0..1000) formatados como real ("0.500"):
  mantém a API inteira (stone) e o arquivo válido.
- Erros devolvem false/"" e explicam via `pdf_ultimo_erro()`; nenhuma escrita
  parcial no documento.

## Consequências

- Escopo 0.1.0 é todo textual: sem imagens nem streams comprimidos, o PDF não
  contém byte 0 e pode ser gravado com `fs.write`.
- A conferência externa (qpdf/pdfinfo/gs) roda na suíte quando as ferramentas
  existem; sem elas, a suíte avisa e pula.
