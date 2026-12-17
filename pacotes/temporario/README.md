# temporario

Cria arquivos e diretórios temporários com nomes únicos (entropia do `random`)
e **remoção restrita ao próprio escopo**: só apaga o que este pacote criou.

Depende de `caminho` e `random` (ofs-libs); `fs` vem da stdlib.

## Proteção contra link simbólico na criação

O runtime não expõe `O_EXCL` nem `O_NOFOLLOW`, e `open(2)` com `O_CREAT`
**segue** link simbólico — um link pré-criado com o nome previsto faria a
gravação tocar o alvo. Sem `lstat`, link dangling também não é detectável.

Aqui o arquivo nasce **dentro de um diretório-envelope recém-criado por
`mkdir(2)`**: `mkdir` não segue link (falha com `EEXIST` se o nome existir) e,
numa pasta que acabou de ser criada, ninguém pode ter pré-criado nada. O custo
é um diretório a mais por arquivo, entregue junto na remoção. Detalhes e
verificação: `docs/adr/0001-link-simbolico.md`.

## Uso

```ofs
attach {F:caminho/para/temporario/lib/temporario.ofs}

forge cam: obsidian = tmp_criar_arquivo("relatorio", ".json");   // cria vazio
fs.write(cam, "{\"ok\":true}");
// ...
tmp_remover(cam);                        // apaga o arquivo e o envelope

forge dir: obsidian = tmp_criar_diretorio("ofs-libs");
// ... usa ...
tmp_remover(dir);                        // apaga a pasta com o conteudo

if (!tmp_validar_local(caminho)) { /* fora de TMPDIR ou com '..' */ }
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `tmp_criar_arquivo(prefixo, sufixo)` | nomes de peça (sem `/`) | caminho, ou `""` |
| `tmp_criar_diretorio(prefixo)` | nome de peça | caminho, ou `""` |
| `tmp_remover(caminho)` | caminho criado por este pacote | `bool` |
| `tmp_validar_local(caminho)` | caminho | `bool` |
| `tmp_base()` | — | base (TMPDIR ou `/tmp`) |

- Prefixo vazio ganha o padrão `ofs`; sufixo vazio vale.
- Prefixo/sufixo com `/`, `..` ou `\` são recusados (criariam subpastas).
- `tmp_remover` recusa **qualquer caminho que não foi criado por este pacote
  no processo atual** — nem arquivo seu criado à mão é apagado. Arquivo
  criado apaga o envelope junto; diretório criado sai com o que tiver dentro.
- Colisão de nome: 8 tentativas com nova entropia por chamada.
- Base: `TMPDIR` (variável de ambiente) ou `/tmp`, igual ao `fs_sys.temp_base`
  da linguagem.

## Testes

```
bash pacotes/temporario/tests/run.sh
```

41 checagens: criar arquivo/diretório (prefixo, sufixo, vazio, com barra
recusado), 20 criações seguidas todas distintas, escrita no arquivo criado,
remoção dentro e fora do escopo (inclusive arquivo criado à mão), remoção de
diretório com conteúdo, `validar_local` (base, dentro, fora, `..`, parecido)
e limpeza completa no fim.

## O que não faz

- **Não faz limpeza global**: não varre a base temporária atrás de arquivos
  velhos; cada temporário sai por `tmp_remover` explícito.
- **Não apaga nada fora do próprio escopo** — nem arquivos seus criados fora
  do pacote.
- Não dá nome em padrão do sistema (`/tmp/tmp.XXXX` do mkstemp): o nome é
  `prefixo.<16 hex>.sufixo` dentro do envelope.
- Sem remoção automática ao sair (o chamador remove; `seal`/`anchor` do OFS
  resolve no lado de quem chama).
- Sem `fsync` (igual ao `arquivo-atomico`: a linguagem não expõe).

## Dependências

- `caminho` ^0.1.0 — juntar caminhos e separar diretório.
- `random` ^0.1.0 — `token_hex` (entropia para os nomes).
- stdlib `fs` (não é dependência de registro).

Decisões: `docs/adr/0001-link-simbolico.md`.
