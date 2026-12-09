# ADR 0001: escopo do subconjunto de YAML

Status: aceito (0.1.0)

## Contexto

O OFS já tem `toml` e `ini` para configuração e `json` no stdlib. Falta um formato com indentação para arquivos de configuração escritos à mão. YAML completo tem âncoras, tags, blocos de texto, múltiplos documentos e tipos implícitos, o que exige um parser grande e fácil de errar.

## Decisão

Implementar só o que cabe em um parser linha a linha com pilha de níveis:

- mapas aninhados por indentação com espaços;
- listas com `- ` de escalares, como filhas de uma chave ou na raiz;
- escalares planos ou entre aspas duplas, sem escapes;
- comentários com `#` no início da linha ou depois de espaço, fora de aspas.

Saída no mesmo formato do `toml`: arrays paralelos de chave completa (`a.b`, `lista.0`) e valor texto. Erros de sintaxe devolvem `-N` com a linha.

## Consequências

- Tipos não são inferidos: `true` e `12` ficam como texto. O chamador converte.
- Mapas dentro de listas não são suportados. Isso precisaria de um formato de saída com estrutura, e a saída plana não representa essa forma sem ambiguidade.
- Fluxo `[...]`/`{...}`, âncoras, tags, `|`/`>`, aspas simples e `---` são erro com linha, nunca lidos em silêncio.
- Um parser maior (tipos, mapas em listas) fica para uma versão futura, com ADR própria.
