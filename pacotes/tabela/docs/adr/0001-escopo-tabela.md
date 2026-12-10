# 0001 — Escopo da biblioteca tabela

Status: aceito (0.1.0).

## Contexto

Pacotes de CLI precisam imprimir listas de registros em colunas. `csv` faz leitura e escrita de CSV e `templates` substitui `{{campos}}` em texto: nenhum dos dois monta grades alinhadas. `cli` lê argumentos e não formata saída.

## Decisão

- A biblioteca gera o texto da tabela (`tabela_renderiza`) e só imprime por `echo` na conveniência `tabela_imprime`.
- Entrada: cabeçalho opcional, células em array plano e `ncols`. Não há array de arrays na linguagem.
- Alinhamento por coluna (0 esquerda, 1 direita). Bordas ASCII simples.
- Largura pela contagem de caracteres UTF-8, porque `ofs_str_len` conta bytes e a linguagem não tem largura visual.
- Sem dependência de `cli`: não há `[deps]` no `ofs.claim`.

## Fora do escopo

Quebra de linha, truncamento, cores, bordas duplas, largura visual de caracteres dupla e leitura de dados. Cada item pede função nova e fica para versões futuras, se houver demanda.
