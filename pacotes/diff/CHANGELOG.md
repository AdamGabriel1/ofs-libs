# Changelog — diff

## 0.1.1 — 2026-12-25

- Cabeçalho de bloco com 0 linhas num lado segue o GNU diff.

## Não publicado

- `unificado`: em bloco com 0 linhas num lado (inserção ou remoção pura), `a`/`c` é a linha anterior, como no GNU diff. Antes era a seguinte, e o `patch` aplicava no lugar errado.

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: diff por linhas pelo algoritmo de Myers.
- `diff_textos`, `diff_linhas`, `linhas`, `tem_mudancas`, `unificado` e os tipos `DiffOp` com `tipo_igual`, `tipo_inserir` e `tipo_remover`.
- Formato unificado simples, com 3 linhas de contexto por padrão (configurável).
