# migra-cli

Linha de comando sobre `migra` (0.2.0+): aplica, reverte e lista migrações de um banco sqlite.

- Código: `lib/migra_cli.ofs` (biblioteca) e `migra-cli.ofs` (entrada de linha de comando).
- Testes: `bash pacotes/migra-cli/tests/run.sh`.
- Estado: beta, versão 0.1.2. Dependências: `migra ^0.2.0`, `cli ^0.1.0`.
- Licença: Apache 2.0 (`LICENSE`).

## Uso

```
ofs run pacotes/migra-cli/migra-cli.ofs -- aplicar  --db=banco.db --migracoes=migracoes.txt
ofs run pacotes/migra-cli/migra-cli.ofs -- listar   --db=banco.db --migracoes=migracoes.txt
ofs run pacotes/migra-cli/migra-cli.ofs -- reverter --db=banco.db --migracoes=migracoes.txt --alvo=1
ofs run pacotes/migra-cli/migra-cli.ofs -- ajuda
```

- `aplicar`: aplica as versões pendentes e mostra quantas foram aplicadas.
- `reverter --alvo=N`: reverte, da maior para a menor, as versões acima de N. `--alvo` é obrigatório.
- `listar`: uma linha por versão: `aplicada em DATA` ou `pendente`.
- `ajuda`: mostra o uso.

## Arquivo de migrações

- Blocos separados por uma linha `---`. O bloco N é a versão N (blocos vazios são ignorados, como no `sqlcli`).
- Dentro do bloco, uma linha `-- down` separa o SQL de reversão. Sem ela, a versão não pode ser revertida.
- A primeira linha do arquivo não pode ser `---`: o separador é lido só entre dois trechos.

Exemplo válido (duas versões; a 1 não tem down, a 2 tem):

```
CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT);
---
CREATE TABLE pedidos (id INTEGER PRIMARY KEY);
-- down
DROP TABLE pedidos;
```

O teste `testes_exemplo_documentado` em `tests/test_migra_cli.ofs` usa este mesmo texto.

## Códigos de saída

- `0`: ok.
- `1`: erro no banco ou nas migrações (a migração que falhou faz rollback).
- `2`: uso incorreto (subcomando desconhecido, falta `--db`, `--db` que não existe, `--migracoes` ausente ou inexistente, `--alvo` que não é número).

`reverter` confere antes que todas as versões a reverter têm `down`. Se alguma não tiver, sai com `1` e não mexe no banco.

## Limites

- Sem lock entre processos: use um processo por banco.
- `--db` aponta para um arquivo sqlite que já existe. Todos os subcomandos (`aplicar`, `reverter`, `listar`) exigem o arquivo: sem ele, saem com `2` com `ERRO banco inexistente` e não criam nada no disco. Para um banco novo, crie o arquivo antes.
- Antes da primeira execução em banco de produção, faça backup do arquivo (`cp banco.db banco.db.bak`), como descrito no README do `migra`.
