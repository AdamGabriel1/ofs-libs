# Changelog — multipart

## 0.1.2 — 2026-12-25

- Parte sem linha em branco é recusada; nova função `multipart.nome_seguro`.

## 0.1.1 — 2026-12-25

- Cabeçalhos de cada parte limitados a 8192 bytes.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `multipart.parse(content_type, corpo, max_parte, max_total)` e `multipart.boundary(content_type)`.
- Partes com `nome`, `filename`, `content_type` e conteúdo em bytes (`Array<stone>`).
- Limites por parte e total; erro para boundary ausente, corpo truncado e parte acima do limite.
- Corrigido antes da publicação: conteúdo de parte com prefixo do delimitador (`\r\n--BOUNDARY` seguido de outro byte) não é mais tomado como delimitador. Teste adicionado.
