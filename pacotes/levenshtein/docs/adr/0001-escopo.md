# ADR 0001: escopo do levenshtein

Status: aceito (0.1.0).

## Contexto

O repositório precisa de distância de edição para busca aproximada (sugestões, correção de digitação). Há o pacote `slug`, que já usa `utf8`, mas nenhum cálculo de distância.

## Decisão

- Distância de Levenshtein clássica: inserção, remoção e substituição com custo 1. Sem transposição.
- Unidade é o caractere Unicode (code point via `utf8.chars`), não o byte, porque o usuário compara textos em português com acento e a contagem por byte daria resultados errados.
- `distancia_ate` retorna `-1` acima do limite, em vez de devolver um valor sentinela positivo, para não confundir com distância real.
- `proximos` filtra e preserva a ordem da lista. Ordenar por distância e ranking ficam fora do escopo: o chamador escolhe a política.
- Memória em duas linhas, e parada antecipada quando o menor valor da linha passa do limite.

## Fora do escopo

- Damerau-Levenshtein (transposição), distância ponderada, normalização de acentos (isso é papel de `slug`), índices de busca (BK-tree, n-gramas) e busca em disco.

## Consequências

- Sem índice, `proximos` é linear na lista. Adequado para listas pequenas e médias.
