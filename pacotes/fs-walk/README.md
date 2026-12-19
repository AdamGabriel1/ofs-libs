# fs-walk

Percorre diretórios recursivamente com filtros de inclusão e exclusão (glob
sobre o caminho relativo à raiz): listagem completa, só arquivos, só
diretórios e tamanho total.

Depende de `glob` e `caminho` (ofs-libs).

## Uso

```ofs
attach {F:caminho/para/fs-walk/lib/fs_walk.ofs}

forge op: FswOpcoes;
op.incluir = "**/*.ofs";        // "" = tudo
op.excluir = "lib/velha/**";   // "" = nada
op.prof_max = 0;               // 0 = sem limite

forge tudo: Array<obsidian> = fsw_listar("projeto", op);
forge fonts: Array<obsidian> = fsw_arquivos("projeto", op);
forge pastas: Array<obsidian> = fsw_diretorios("projeto", op);
forge bytes: stone = fsw_tamanho_total("projeto", op);
```

## API

| Função | Saída |
|---|---|
| `fsw_listar(diretorio, opcoes)` | arquivos, pastas e links que passam (ordem alfabética) |
| `fsw_arquivos(diretorio, opcoes)` | só arquivos |
| `fsw_diretorios(diretorio, opcoes)` | só pastas reais (a raiz não entra) |
| `fsw_tamanho_total(diretorio, opcoes)` | soma dos tamanhos dos arquivos |

`FswOpcoes { incluir, excluir, prof_max }`: `incluir`/`excluir` casam o
caminho **relativo** à raiz com `glob_match` (`*` não cruza `/`, `**` cruza —
`**/*.txt` pega em qualquer nível; exclusão ganha de inclusão). `prof_max`:
`1` = só o nível da raiz, `2` = mais um nível, `0` = sem limite.

## Links simbólicos e permissões

- **Link simbólico não é seguido nunca** (nem "por padrão"): a entrada lê o
  `d_type` do `readdir` direto (como o `fs_sys` da linguagem), então pastas de
  verdade descem e link não — ciclo por link é impossível por construção.
  O link aparece em `fsw_listar` (é uma entrada), mas **não** entra em
  `fsw_arquivos` nem no tamanho: sem seguir o link, alvo e tamanho são
  desconhecidos.
- Pasta sem permissão: o `opendir` falha e ela sai sem conteúdo (ela mesma
  continua listada pelo pai). **Limitação**: sem `errno` não dá para distinguir
  "vazia" de "negada" — ver `docs/adr/0001-limites.md`.
- Passar um link como RAIZ segue o link (a raiz é escolha sua).

## Testes

```
bash pacotes/fs-walk/tests/run.sh
```

O `run.sh` monta a árvore em bash — inclusive um link simbólico para pasta e
uma pasta `chmod 000` — e roda 51 checagens: listagem completa e ordenada,
arquivos/diretórios/tamanho, filtros (`**/*.txt`, `sub/**`, exclusão, exclusão
vencendo inclusão), profundidade 1 e 2, pasta inexistente, vazia, arquivo
como raiz e a cobertura do link (aparece, não é seguido, não conta no tamanho).

## O que não faz

- Não monitora mudanças (inotify) nem altera arquivo nenhum.
- Não segue link simbólico — nem existe opção para seguir (detecção de ciclo
  com lstat não disponível; escolha consciente, ver ADR).
- Não devolve datas/permissões/tamanhos por entrada (só o total).
- Pasta ilegível é indistinguível de vazia (sem `errno` no runtime).
- Sem paralelismo nem limite de tempo: pastas enormes são problema do chamador.

## Dependências

- `glob` ^0.1.0 — casamento de padrão com `*`, `**`, `?`.
- `caminho` ^0.1.0 — juntar caminhos como texto.
- stdlib `fs`/`fs_abi` (não são dependências de registro) para `size` e os
  offsets do `dirent`.

## Dependências da stdlib (pendente: L1)

Não compila com a stdlib instalada. Ausentes:

- `fs.is_dir` (usada em `fsw_classe` para `DT_UNKNOWN`).
- `fs_abi.type_off()` e `fs_abi.name_off()`: não existe módulo `fs_abi` na
  stdlib. São os offsets de `d_type` e `d_name` do `dirent`. L1 precisa
  expô-los, ou o pacote define os offsets por conta própria (rift `bind`).
- `fsw_opendir` e `fsw_readdir` são `rift ... bind "opendir"/"readdir" abi c`
  e não dependem de L1.

Teste que liga quando L1 entrar: `bash pacotes/fs-walk/tests/run.sh`.
