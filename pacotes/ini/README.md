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

- Comentários começam com `;` ou `#` fora de aspas.
- Valores entre aspas simples ou duplas; sem escapes. Depois da aspa de fechamento não pode haver nada.
- Linha sem `=`, chave inválida, seção vazia ou sem `]`, aspa não fechada e chave repetida na mesma seção são erros.

## Limites

Sem escapes, sem multilinha, sem `export` no `.env`.

`#` ou `;` fora de aspas inicia comentário, mesmo sem espaço antes: `porta=5432#teste` vale `5432`, e
`cor = a;b` vale `a`. Para manter o caractere, ponha o valor entre aspas. Secao com `]` no nome (`[a]b]`) é erro.

Licença: Apache 2.0 (`LICENSE`).
