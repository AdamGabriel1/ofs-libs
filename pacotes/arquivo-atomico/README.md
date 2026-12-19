# arquivo-atomico

Grava arquivo de forma atômica: um temporário **no mesmo diretório** do destino
e uma renomeação por cima do destino (`rename(2)` é atômico dentro do mesmo
sistema de arquivos). Também expõe a substituição sozinha (`aat_substituir`) e
a validação do destino.

Depende de `caminho` (ofs-libs) para as partes de caminho; `fs` e `chrono`
vem da stdlib.

## Uso

```ofs
attach {F:caminho/para/arquivo-atomico/lib/arquivo_atomico.ofs}

forge r: ArqRes = aat_gravar("dados.json", "{\"ok\": true}");
if (!r.ok) { echo(r.erro); }

if (aat_validar_destino("dados.json")) {
    aat_substituir("dados.novo", "dados.json");
}
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `aat_gravar(destino, conteudo)` | caminho + texto | `ArqRes { ok, erro }` |
| `aat_substituir(origem, destino)` | dois caminhos | `ArqRes { ok, erro }` |
| `aat_validar_destino(destino)` | caminho | `bool` |

`aat_validar_destino`: destino não vazio, sem barra no fim, sem `..` na rota,
não é `.`/`..`, e a pasta dele existe. Falha devolve `ok=false` com mensagem em
`erro`, sem gravar nada e **sem deixar temporário** — o destino original fica
intacto em qualquer erro.

## O que atomicidade significa aqui

- Um leitor nunca vê o arquivo **meio escrito**: o destino só muda quando o
  conteúdo completo chega por rename.
- **Limitação (sem fsync na OFS)**: a renomeação é atômica, mas em caso de
  queda de energia o conteúdo do temporário pode não ter chegado ao disco.
  A linguagem reserva os números de syscall (`SYS_fsync`/`SYS_fdatasync` em
  `xenolith_reserva`) mas nenhuma stdlib os chama — verificado no código-fonte
  (detalhes em `docs/adr/0001-fsync.md`).
- O temporário fica no mesmo diretório do destino porque o `rename(2)` só é
  atômico dentro do mesmo sistema de arquivos.

## Testes

```
bash pacotes/arquivo-atomico/tests/run.sh
```

36 checagens: gravar novo/substituir/vazio/UTF-8/100 KB, recusas (pasta como
destino, pasta inexistente, vazio, barra no fim, `..`), substituição com
origem inexistente/destino pasta, destino intacto após recusa, e **nenhum
`.tmp` sobrando** em nenhum caminho.

## O que não faz

- Não faz transação entre arquivos (multi-arquivo tudo-ou-nada).
- Não faz backup nem rotação (`.1`, `.bak`).
- Não grava binário com byte 0: `fs.write` recebe `obsidian` (texto).
- Não expõe fsync nem promete durabilidade contra falha de máquina.
- Não usa link simbólico como destino (não é seguido de propósito? —
  `rename` substitui o link, não o alvo; documentado aqui).

## Dependências

- `caminho` ^0.1.0 (ofs-libs) — `caminho_dir` e família, sem tocar no disco.
- stdlib `fs` e `chrono` (não são dependências de registro).

## Dependências da stdlib (pendente: L1)

Não compila com a stdlib instalada. Funções `fs.*` ausentes em `stdlib/fs.ofs`:

- `lib/arquivo_atomico.ofs`: `fs.is_dir`, `fs.remove`, `fs.rename`.
- `tests/test_arquivo_atomico.ofs`: `fs.list`, `fs.mkdir`, `fs.remove_all`.

Teste que liga quando L1 entrar: `bash pacotes/arquivo-atomico/tests/run.sh`.
