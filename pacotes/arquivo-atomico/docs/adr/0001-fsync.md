# ADR 0001: fsync não exposto — durabilidade é limitação conhecida

## Status

Aceito (limitação documentada).

## Contexto

O pedido pedia gravação atômica com "confirmação no código da OFS se há chamada
de renomeação atômica e de sincronização (fsync)". A verificação:

- **rename atômico existe**: `fs.rename` chama `rename(2)` por `fs_sys.move`
  (ofs/stdlib/fs_sys.ofs) — atômico dentro do mesmo sistema de arquivos.
- **fsync não existe como API**: os números de syscall estão reservados
  (`ofs/stdlib/xenolith_reserva/sys_linux_x86_64.ofs`, `SYS_fsync = 74`,
  `SYS_fdatasync = 75`), mas nenhuma função da stdlib (`fs.ofs`, `xenolith.ofs`,
  `fs_abi*`) os invoca. Um programa OFS não tem, hoje, forma portátil de
  pedir fsync — a não ser assembly inline (`quartz`), fora do escopo deste pacote.

## Decisão

- Gravar em dois passos: temporário no MESMO diretório (garante o rename
  atômico, que só vale dentro do mesmo sistema de arquivos) + `fs.rename`.
- Documentar no README: a troca do destino é atômica; a durabilidade em caso de
  queda de energia não é garantida sem fsync.
- Temporário com nome único (nano segundos + contador); sem O_EXCL no
  `xen_open` a criação exclusiva não é possível, então a unicidade é
  probabilística com checagem e até 3 tentativas.
- Erro devolve `ArqRes.ok=false` com mensagem, apaga o temporário que sobrou
  e nunca toca o destino original.

## Consequências

- Se a linguagem expor fsync, o caminho é: gravar temporário → fsync no
  descritor → rename → fsync no diretório; o pacote ganha uma revisão com
  isso documentado no CHANGELOG.
- Quem precisa de durabilidade hoje deve aceitar a janela de perda ou usar
  `quartz` por conta própria.
