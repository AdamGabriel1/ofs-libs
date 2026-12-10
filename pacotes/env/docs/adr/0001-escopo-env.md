# ADR 0001: Escopo da biblioteca env

- Status: aceita (0.1.0, beta)
- Data: 2026-12-09

## Contexto

`ini` já lê `.env` (`ini_parse`, `CHAVE="valor"`, sem `export`). Ele não lê variáveis do processo nem expande referências. Os pontos que faltavam:

1. Precedência entre variável do sistema (`getenv`) e arquivo.
2. Interpolação `${NOME}`.
3. Leitura do arquivo por caminho, com ausência tratada como "sem variáveis".

O OFS lê variáveis do processo com `extern vein getenv(name: obsidian) -> obsidian`, que devolve `null` quando a variável não existe (usado em `tools/quarry/quarry_json.ofs`).

## Decisão

- `env` depende de `ini` (`[deps]`) e reutiliza `ini_parse`, `ini_get`, `ini_tem`, `ini_indice` e `ini_chave_ok`. `ini` não foi alterado.
- Precedência: variável do sistema definida (mesmo vazia) vence o arquivo.
- Interpolação `${NOME}` só no valor vindo do arquivo, um nível, sem recursão. Nome indefinido vira vazio. `${` sem `}` ou nome inválido fica literal. Sem escape para `$`.
- Erros: só `-N` com o número da linha (herdado de `ini_parse`). Nenhum valor aparece em erro.
- Fora de escopo: `export` no arquivo, escapes, multilinha, arquivos em cascata (`.env.local`), recursão em `${}`.

## Consequências

- `env` só pode ser publicado depois que `ini` estiver no registro (hoje `ini` está "fora do registro"). Sem isso, `ofs quarry add env` não instala a dependência.
- Os testes apontam `OFS_LIB_PATH` para `pacotes/ini/lib` (ver `tests/run.sh`).
