# patch

Aplica um diff unificado a um texto, o inverso de `pacotes/diff`. MVP: sem fuzzy matching. Se o contexto não bater, a aplicação falha com erro apontando a hunk.

Status: beta, 0.1.0. **Fora do registro**: não está em `registry.json`, não tem release e não foi publicado. Dependência: `pacotes/diff` (usa `diff.linhas`), declarada em `[deps]` do `ofs.claim`.

## Uso

```ofs
attach {patch}

core main() {
    forge r: PatchRes = patch.aplica("a\nb\nc\n", "@@ -1,3 +1,3 @@\n a\n-b\n+B\n c\n");
    if (r.ok) { echo(r.texto); } else { echo(r.erro); }   // "a\nB\nc\n"
}
```

Para o código-fonte, `attach {F:lib/patch.ofs}` também funciona, desde que `pacotes/diff/lib` esteja no caminho de busca (`OFS_LIB_PATH`, ver `tests/run.sh`).

## API

| Função | Retorno | Descrição |
|---|---|---|
| `patch.aplica(original, diff)` | `PatchRes { ok: bool, texto: obsidian, erro: obsidian }` | Aplica o diff. `ok = false` com `erro` preenchido se falhar; `texto` fica `""`. |

## Formato aceito

- Cabeçalho `--- ` e `+++ ` antes das hunks são ignorados.
- Hunk `@@ -a[,b] +c[,d] @@`. O número de linhas (`b`, `d`) é lido pelo cabeçalho e usado para consumir o corpo; `b` omitido vale 1.
- Corpo: ` ` (contexto), `-` (remoção), `+` (inclusão). Linhas de contexto e remoção têm de bater com o original, linha a linha.
- `\ No newline at end of file` tira o LF da linha anterior.
- Diff vazio, ou só com cabeçalho, devolve o original sem mudança.
- Hunk de só inserção (`b = 0`): `a` é a linha após a qual se insere, como no GNU diff. Ex.: `@@ -0,0 +1,1 @@` insere no início.

## Erros

`ok = false` e `erro` com a causa. Principais:

- `entrada binaria: byte nulo`: original ou diff contém byte 0. Nunca dispara com texto `obsidian` (ver Limites).
- `hunk N (linha L do diff): contexto nao bate na linha O do original: esperado "...", encontrado "..."`.
- `hunk N ...: fora de ordem ou alem do fim do original`, `cabecalho invalido`, `linha invalida`, `hunk incompleta`, `mais linhas do que o cabecalho diz`.
- `linha L do diff fora de hunk`.

## CRLF e LF

Regra explícita:

1. Ao comparar contexto e remoção, um CR final de cada linha é ignorado. `"b\r"` bate com `"b"`.
2. Linhas copiadas do original mantêm os próprios bytes, inclusive o CR.
3. Linhas novas (`+`) não levam CR no conteúdo. Terminam com CRLF se a primeira linha do original termina em CR; senão terminam com LF.
4. Um original sem LF final continua sem LF final, salvo se o diff trouxer uma linha nova depois dele.

## Limites

- Sem fuzzy matching: nenhum deslocamento de hunk nem tolerância a contexto diferente. O MVP falha.
- shortcut: byte nulo não é detectado nem recusado. `obsidian` é texto terminado em NUL (`\x00` e `\u0000` são erro de compilação), então o OFS não tem como entregar ao `patch` um texto com byte 0 no meio: `ofs_str_len` para no primeiro NUL, e a entrada chega truncada sem erro. A checagem `tem_nulo` só pega NUL que exista dentro de um `obsidian`, o que o runtime não produz. Não há teste de entrada binária. Atualizar quando `patch` receber entrada em bytes com comprimento explícito (ptr + n, como `pacotes/codificacao/lib/cod_bytes.ofs`) ou quando o OFS tiver texto com NUL.
- Texto inteiro em memória e concatenação quadrática na montagem da saída.
- A marca `\ No newline` é aplicada sem validar contra o original. Um diff com marca errada não falha.
- Hunks com `a` e `b` estouram `stone` com números muito grandes; o limite de faixa pega a maioria dos casos, não todos.

## Testes

```bash
bash pacotes/patch/tests/run.sh
```

Cobre: hunk simples, várias hunks, contexto que não bate, sem newline final, CRLF, diff vazio, inserção no início, ida e volta com `diff.unificado` (inserção pura no início, meio e fim; remoção pura; substituição; vazio para cheio). Entrada binária: sem teste (ver Limites).

Licença Apache-2.0. `LICENSE` ainda não foi copiado para este pacote (ver `CONTRIBUTING.md`).
