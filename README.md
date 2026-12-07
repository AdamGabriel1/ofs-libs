# ofs-libs

Projetos da fase 4 em OFS. Cada subprojeto tem seu README e seu ADR em `docs/adr/`.
Licença: Apache 2.0 (`LICENSE`). Origens de código copiado estão em `NOTICE`.
Todas as suítes usam o `ofs` do PATH (`/usr/bin/ofs`), sem carregar `ofs.env`.

## Subprojetos

| Caminho | O que é | Como testar (a partir da raiz) |
|---|---|---|
| `.` (raiz: `lib/`, `tests/`, `docs/`) | `pcombinator`: biblioteca de parser combinators (ADR 0001) | `bash tests/run.sh` |
| `regex/` | Motor de expressões regulares sem captura (`regex/lib/regex.ofs`). Ver `regex/README.md` | `bash regex/tests/run.sh` |
| `compressao/` | DEFLATE (RFC 1951), zlib, gzip, Adler-32 e CRC-32 (`compressao/lib/`). Interop precisa de `python3` | `bash compressao/tests/run.sh` |
| `websocket/` | Servidor e cliente WebSocket (RFC 6455) em loopback 127.0.0.1 (`websocket/lib/`) | `bash websocket/tests/run.sh` |
| `redis/` | Cliente Redis RESP2 com comandos de alto nível (`redis/lib/`). Usa servidor falso na porta 19601 | `bash redis/tests/run.sh` |

Os testes de `websocket/` e `redis/` abrem portas fixas em 127.0.0.1. Se alguma estiver ocupada, o teste correspondente falha.

Pastas compartilhadas: `tests/suite_lib.sh` (critério PASS/FAIL comum às suítes de regex, compressao, websocket e redis)
e `docs/adr/` (ADR do pcombinator).

## pcombinator (raiz)

Biblioteca de parser combinators em OFS (ADR 0001, `docs/adr/0001-desenho-pcombinator.md`).

### Uso

```ofs
attach {F:lib/pcombinator.ofs}

core main() {
    forge ab = pc_seq(pc_char(97), pc_char(98));
    echo(ab("ab", 0).ok);            // true
    echo(pc_run(ab, "abc").erro);    // 4 (sobra texto)
}
```

Todo parser tem a forma `vein(obsidian, stone) -> PcRes`, recebendo o texto e a posicao inicial.
`PcRes` tem `ok`, `pos` (em sucesso, posicao apos o casamento; em falha, onde ocorreu o erro),
`valor` (escalar) e `erro` (0 = sem erro, 1 = falha de casamento de `pc_char`, incluindo fim de texto, 3 = literal, 4 = sobra texto em `pc_run`). O codigo 2 e reservado e nao e emitido.

### API

| Funcao | Descricao |
|---|---|
| `pc_char(c)` | casa um byte |
| `pc_literal(s)` | casa um texto |
| `pc_seq(a, b)` | sequencia |
| `pc_alt(a, b)` | alternativa com recuo |
| `pc_many0(p)` / `pc_many1(p)` | repeticao |
| `pc_opt(p)` | opcional |
| `pc_map(p, f)` | transforma `valor` com `f: vein(stone) -> stone` |
| `pc_look(p)` | lookahead, nao avanca `pos` |
| `pc_run(p, s)` | executa do inicio e exige consumir todo o texto |

Testes: `bash tests/run.sh` (a partir da raiz).

### Limitacoes

- Posicao e por byte, nao por caractere Unicode. A validacao cobre apenas entrada ASCII.
- Texto termina em NUL: o byte 0 nao pode aparecer no conteudo. O fim do texto e `ofs_str_len`.
- Sem arvore de valores: `valor` e escalar.
- `pc_map` aceita somente `vein(stone) -> stone`.
- Recursao exige um vein nomeado por nao-terminal; nao ha combinador de ponto fixo.
- Mensagens de erro sao codigos numericos.
