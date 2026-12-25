# ini

Leitura de arquivos INI e `.env`: `[secao]`, `chave = valor`, comentários, aspas.

- Código: `lib/`. Entrada: `lib/ini.ofs`.
- Testes: `bash pacotes/ini/tests/run.sh`.
- Estado: beta, sem dependências.

## Uso

```
forge secoes: Array<obsidian> = [];
forge chaves: Array<obsidian> = [];
forge valores: Array<obsidian> = [];
forge n: stone = ini_parse(texto, secoes, chaves, valores);   // pares, ou -N se a linha N e invalida
forge host: obsidian = ini_get(secoes, chaves, valores, "db", "host");  // "" se ausente
forge tem: bool = ini_tem(secoes, chaves, "db", "host");
```

Chave fora de qualquer `[secao]` tem secao `""`. O mesmo formato serve para `.env` (`CHAVE="valor"`).

## Regras

- Comentários começam com `;` ou `#` fora de aspas, no início da linha, depois de espaço, depois de `]` de seção ou depois de fechar aspas.
- Com erro, os arrays ficam como estavam.
- Valores entre aspas simples ou duplas; sem escapes. Depois da aspa de fechamento não pode haver nada.
- Linha sem `=`, chave inválida, seção vazia ou sem `]`, aspa não fechada e chave repetida na mesma seção são erros.

## Limites

Sem escapes, sem multilinha, sem `export` no `.env`.

Um `#` ou `;` colado ao valor faz parte dele: `senha=abc#123` vale `abc#123`, e `cor = a;b` vale `a;b`.
Para comentar no fim da linha, deixe um espaço antes. Secao com `]` no nome (`[a]b]`) é erro.

Licença: Apache 2.0 (`LICENSE`).
