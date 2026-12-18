# ADR 0001: d_type direto, link não seguido e pasta ilegível

## Status

Aceito.

## Contexto

O pedido pedia cuidado com "links simbólicos, ciclos e diretórios sem
permissão", não seguindo link por padrão. Verificado no código da linguagem:

- `fs_sys.entries` marca pasta de verdade com "/" no fim do nome (via d_type
  do readdir) e link simbólico sai sem a marca — mas o marcador "/"" não
  distingue FIFO/socket de arquivo, e o `fs.list` da stdlib esconde a marca.
- `fs_abi` expõe os offsets do `dirent` (`name_off`, `type_off`), e
  `opendir/readdir/closedir` são invocáveis por `rift vein` — o mesmo
  mecanismo que o próprio `fs_sys` usa.

## Decisão

- O pacote abre os diretórios ele mesmo (rift `opendir/readdir/closedir` +
  `fs_abi`) para ler `d_type` de cada entrada: `DT_DIR` desce, `DT_LNK` é
  link (listado, nunca seguido, fora de arquivos e do tamanho), o resto é
  arquivo. `DT_UNKNOWN` cai no teste `is_dir` (como o stdlib faz); nesse
  caso link é indistinguível.
- Links não seguidos ⇒ ciclos impossíveis; nada de lstat (não existe no
  runtime).
- Pasta sem permissão: `opendir` devolve null ⇒ sem conteúdo; a pasta em si
  continua listada pelo pai. Sem `errno`, ilegível ≡ vazia (documentado).
- Filtros sobre o caminho relativo (glob), porque casar caminho absoluto
  amarraria o padrão à raiz.

## Consequências

- Uma cópia local do `_cstr`/`_byte` do `fs_sys` vive no pacote (padrão da
  casa: cada pacote traz seus helpers de byte).
- Se a linguagem expuser `lstat`, dá para oferecer "seguir links" com
  detecção de ciclo — anotado para uma revisão futura.
