# ADR 0001: escopo e tabela do mime-tipos

## Status

Aceito.

## Contexto

O pedido era "identifica tipos MIME a partir de extensões e lista extensões de
um tipo", com referência ao RFC 6838 — que define a *estrutura* de um tipo, não
a tabela extensão→tipo (isso é convenção de cada sistema/IANA).

## Decisão

- Tabela curada de 62 extensões, todas com tipo IANA registrado ou com o
  formato `x-` clássico de facto (`application/x-tar`, `video/x-msvideo`).
  Sem entrada inventada.
- Estrutura separada em duas listas paralelas geradas em par (extensão, tipo),
  alinhadas por construção; o teste confere que toda extensão devolve tipo
  estruturalmente válido.
- `mime_e_binario` devolve `true` para tipo válido desconhecido: sem inspeção
  de conteúdo, assumir binário é o lado seguro (texto é whitelist).
- Tipos com parâmetros (`; charset=utf-8`) são aceitos em `e_texto`/`e_binario`
  (parâmetros são descartados) e integralmente validados em `mime_validar`
  (nome, `=`, valor token ou entre aspas).

## Consequências

- Extensão fora da tabela devolve "" — o chamador decide o fallback
  (`application/octet-stream` é a escolha usual e está na tabela via `bin`).
- A tabela cresce por PR, uma entrada por linha, sem sinonímia automática.
