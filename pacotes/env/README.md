# env

Carrega um `.env` com precedência clara: **variável do sistema > arquivo**. Interpolação `${NOME}` opcional.

- Código: `lib/env.ofs`. Testes: `bash pacotes/env/tests/run.sh`.
- Dependência: `ini` (`[deps]`), usado para o parser de `CHAVE="valor"`.
- Estado: beta, 0.1.0.

## Diferença para `ini`

| | `ini` | `env` |
|---|---|---|
| Lê `.env` | sim, só o texto | sim, lendo o arquivo por caminho |
| Variável do processo (`getenv`) | não | sim |
| Precedência sistema > arquivo | não | sim |
| `${NOME}` no valor | não | sim (um nível) |

Se você só precisa do parser, use `ini`. Use `env` quando o valor deve poder vir do ambiente do processo.

## Uso

```
forge secoes: Array<obsidian> = [];
forge chaves: Array<obsidian> = [];
forge valores: Array<obsidian> = [];
forge n: stone = env_carrega(".env", secoes, chaves, valores);  // pares; 0 se o arquivo não existe; -N se a linha N é inválida
forge porta: obsidian = env_valor(secoes, chaves, valores, "PORTA");  // sistema > arquivo; "" se ausente
forge tem: bool = env_tem(secoes, chaves, valores, "PORTA");
```

Para texto já em memória, use `env_parse(texto, secoes, chaves, valores)`.

## Interpolação

```
HOST=localhost
URL=http://${HOST}:8080
```

- `${NOME}` usa o valor final de `NOME` (sistema, senão arquivo, sem expandir de novo).
- Nome indefinido vira vazio.
- `${` sem `}` e `$HOST` (sem chaves) ficam literais.
- Não há escape para `$`, e não há recursão: `A=${B}` com `B=${C}` devolve `${C}` no lugar de `B`.

## Regras

- Herdadas de `ini`: `;` ou `#` só abrem comentário no início da linha, depois de espaço ou de fechar aspas (`SENHA=abc#123` fica inteira); aspas simples ou duplas sem escapes; `export` não é suportado.
- `.env` não tem seções: uma linha `[x]` é erro (`-N`). BOM no início do arquivo é ignorado.
- Erros carregam só o número da linha, nunca o valor.

## Limites

Sem escapes, sem multilinha, sem `export`, sem recursão em `${}`, sem arquivos em cascata (`.env.local`).

Licença: Apache 2.0 (`LICENSE`).
