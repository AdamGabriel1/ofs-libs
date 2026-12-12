# regex

Motor de expressões regulares em OFS (fase 4).

Pipeline: padrão → árvore de sintaxe (arrays de nós) → programa Thompson → simulação Pike.
Não há retrocesso, então o tempo cresce linearmente com o texto mesmo em padrões como `(a*)*b`.

## Uso

```ofs
attach {F:lib/regex.ofs}

core main() {
    forge re: Re = re_compilar("(\\d+)-x|[a-c]+");
    if (re.ok) {
        forge m: ReMatch = re_busca(re, "pedido 2026-x ok", 0);   // m.ini = 7, m.fim = 13
        forge inteiro: bool = re_casa(re, "bca");                 // true
    }
}
```

`re_compilar` devolve um `Re`. Se `re.ok` for falso, `re.erro` diz o motivo.

## API

| Função | Descrição |
|---|---|
| `re_compilar(padrao) -> Re` | compila; `ok` e `erro` (0 = sem erro) |
| `re_busca(re, s, inicio) -> ReMatch` | primeira ocorrência a partir de `inicio`; `ok`, `ini`, `fim` (fim exclusivo) |
| `re_casa(re, s) -> bool` | casa o padrão inteiro com `s` |

Semântica: **leftmost-longest**. Entre as ocorrências, vence a que começa mais à esquerda e, nela, a mais longa.
Isso difere do Perl/PCRE, que pega a primeira alternativa que casa (`a|ab` em `ab` dá `a` no Perl e `ab` aqui).

## Sintaxe

| Construção | Significado |
|---|---|
| `abc` | literal |
| `.` | qualquer byte |
| `[a-z0-9_]`, `[^...]` | classe, com intervalos e negação |
| `\d`, `\w`, `\s` | classes embutidas (dígito, palavra, espaço) |
| `\X` | `X` literal (ex.: `\.`, `\(`, `\[`) |
| `(...)` | agrupamento |
| `A\|B` | alternativa |
| `*`, `+`, `?` | repetição |

## Códigos de erro (`Re.erro`)

| Código | Caso |
|---|---|
| 1 | `\` no fim do padrão |
| 2 | `(` sem `)` |
| 3 | `)` sem `(` |
| 4 | `[` sem `]` |
| 5 | classe vazia (`[]`) |
| 6 | quantificador sem átomo (`*a`, `a|+`) |
| 7 | intervalo invertido (`[z-a]`) |
| 8 | padrão grande demais (mais de 20000 nós) |

## Testes

```bash
bash pacotes/regex/tests/run.sh   # a partir da raiz; usa `ofs` do PATH
```

42 verificações em `tests/test_regex.ofs`, cobrindo casamento inteiro, busca, quantificadores, classes,
escapes, alternativas, erros de compilação e um caso de retrocesso catastrófico (`(a*)*b` sobre 2000 `a`).

## Bug conhecido do runtime do ofs (não do regex)

Relatado no repositório da linguagem: Samwns/Obsidian-Fault-Script issue #3.

Caso mínimo observado (`ofs` em `/usr/bin/ofs`, `ofs-fase4` em 2026-12-06): o programa abaixo, rodado com
`ofs run`, termina com SIGSEGV (exit 139, "Falha de segmentação", imagem do núcleo gravada) já no
processo `ofscc`. Não chega a imprimir a saída.

```ofs
attach {F:lib/regex.ofs}
core main() {
    forge re: Re = re_compilar("(a*)*b");
    forge longo: obsidian = "";
    forge k: stone = 0;
    while (k < 200) { longo = longo + "a"; k = k + 1; }
    echo(re_casa(re, longo + "c"));   // esperado: false
}
```

- Com 20, 50, 100 ou 150 `a`, não trava. Com 200, trava, de forma não estável entre execuções.
- `ofs run` com `OFS_OPT=0` às vezes passa e às vezes trava; `ofs build` do mesmo fonte gera binário que roda e imprime `false`.
- O motor de regex não é a causa provável: o mesmo código compila e executa via `ofs build`.
  Não alterado no `ofs` (fora do escopo deste repositório).
- O contorno `OFS_CRYSTALLIZE=0` já é o padrão de `tests/suite_lib.sh`, então `bash pacotes/regex/tests/run.sh`
  passa sem configuração. O crash aparece só com `OFS_CRYSTALLIZE=1` (cache de bibliotecas ligado), e o
  runner reporta `FAIL test_regex (exit 139)` nesse caso.

## Limitações

- **Sem grupos de captura**: `(...)` só agrupa. Não há como ler o texto de cada grupo.
- **Sem âncoras** `^` e `$`: são caracteres literais. Use `re_casa` para casar o texto inteiro.
- **Sem `{n,m}`**, lookahead, referências a grupos e classes Unicode.
- **Por byte, não por caractere**: `.` e classes consomem um byte. Texto UTF-8 fora do ASCII casa byte a byte.
- **Sem NUL no texto**: o texto termina em NUL, como nas outras bibliotecas da fase 4.
- Não há cache de padrões compilados: `re_compilar` deve ser chamado uma vez por padrão e reutilizado.

**Causa identificada (backtrace obtido com um handler de SIGSEGV via LD_PRELOAD):** o crash ocorre dentro da
biblioteca compilada em cache, `~/.cache/ofs/quartz/*.so`, na função `re_casa_op`, chamada pela FFI do
interpretador (`interpreter__ffi_invoke`). O endereço de falha é `0x3`. Com `OFS_CRYSTALLIZE=0` o programa
mínimo e as suítes de regex e redis passam. Os runners de `tests/suite_lib.sh` agora definem
`OFS_CRYSTALLIZE=0` por padrão; isso é um contorno até o runtime ser corrigido.
