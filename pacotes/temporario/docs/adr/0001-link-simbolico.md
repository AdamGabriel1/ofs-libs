# ADR 0001: link simbólico e escopo da remoção

## Status

Aceito.

## Contexto

O pedido pedia cuidado com "colisões, permissões e links simbólicos", remoção
explícita e "não apaga nada fora do próprio escopo". Verificado no código da
linguagem:

- `fs.write` chama `creat`/`open(O_CREAT)` — **segue** link simbólico.
- Não há `lstat`, `O_EXCL` ou `O_NOFOLLOW` em nenhuma camada (`fs.ofs`,
  `fs_sys.ofs`, `xenolith.ofs`). Link dangling é indetectável.

## Decisão

- Criar arquivo em dois passos: (1) `mkdir` de um diretório-envelope com nome
  aleatório — `mkdir(2)` não segue link e falha com `EEXIST` se o nome já
  existir; (2) o arquivo dentro dessa pasta nova, onde nada pode ter sido
  pré-criado. Isso fecha o buraco do link simbólico pré-criado sem precisar de
  O_NOFOLLOW.
- Colisão: nome com 16 hex de entropia (`random.token_hex`) + até 8
  tentativas.
- Escopo da remoção: registro interno dos caminhos criados no processo;
  `tmp_remover` só aceita esses. O envelope sai junto com o arquivo.
- Diretório temporário: `mkdir` direto (já seguro contra link por natureza).
- `tmp_validar_local`: dentro da base, sem `..`, sem escape por prefixo
  parecido; a raiz da base faz parte do escopo.

## Consequências

- Um arquivo temporário custa um diretório-envelope extra (e ele some na
  remoção — sem vazamento).
- Quem quiser forma `mkstemp` (arquivo solto na base) deve esperar a
  linguagem expor `O_EXCL`/`O_NOFOLLOW`; o ADR deixa o caminho.
