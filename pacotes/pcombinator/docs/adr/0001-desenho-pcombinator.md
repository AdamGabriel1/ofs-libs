# ADR 0001: Desenho da biblioteca pcombinator (parser combinators em OFS)

- Status: proposto (etapa T02, sem código de produção)
- Data: 2026-12-04
- Escopo: API pública, modelo de resultado, estratégia de recursão, estrutura de arquivos, plano de testes e riscos.

## Contexto

A fase 4 do projeto pede uma biblioteca de parser combinators escrita em OFS, para que programas OFS possam montar analisadores de texto a partir de pequenos parsers compostos. A análise T01 e o spike em `spike/` levantaram estas restrições da linguagem:

- Tipo de função só com assinatura exata: um parâmetro `vein(...) -> T` aceita apenas funções com a mesma assinatura.
- `geode` captura por valor. Não é possível reatribuir uma captura dentro do geode.
- `strata` só aceita payload escalar.
- Texto é terminado em NUL: o byte 0 não pode aparecer no conteúdo.
- `ofs_str_char_at` devolve -1 fora do limite. `ofs_str_len` existe e foi usado nas provas abaixo.
- `match` é instrução, não expressão.
- O compilador reescreve ponto-e-vírgula: usar `;` sempre.
- Palavras reservadas que não podem ser nomes: `seal`, `mine`, `layout`, `intent`, `default`, `core`.
- O nome `map` colide com a stdlib: a biblioteca não usa `map` como identificador.

Validação feita com `ofs run` (PATH=/home/adam/.local/bin:$PATH):

| Prova | Arquivo | Resultado |
|---|---|---|
| Sequência de `lit` com geode: `seq(lit(97), lit(98))` | `spike/ex1.ofs` | `true` em "ab", `false` em "ac" |
| Monolith com `Array<Node>` auto-referente | `spike/ex2.ofs` | imprime `1` |
| Recursão mútua `par`/`impar` por veins nomeados | `spike/ex3.ofs` | `par(10)` imprime `1` |
| Repetição (`many0`) com laço `while` dentro de geode, alternativa com recuo | scratchpad `t02/rep.ofs` | `many0` consome "aaa" (pos 3); vazio em "b" (pos 0); `alt` recupera em "ab" (`true`) |
| `pc_map` recebendo `f: vein(stone) -> stone` como parâmetro, lookahead `pc_look`, `ofs_str_len` | scratchpad `t02/map.ofs` | `dobro` aplicado (194 = 97*2); lookahead não avança pos (0); erro preenchido (1) |

As provas acima foram escritas em scratchpad e não fazem parte da entrega; o spike do repositório cobre só `ex1` a `ex3`.

## Decisão

### 1. Modelo de resultado

Um único monolith, com campos escalares:

```ofs
monolith PcRes { ok: bool  pos: stone  valor: stone  erro: stone }
```

- `ok`: o parser casou.
- `pos`: em sucesso, a posição após o casamento (índice por byte). Em falha, a posição onde o erro ocorreu.
- `valor`: valor escalar produzido (por exemplo, o código do caractere casado ou o resultado de `pc_map`). Sem árvore de valores: só escalar.
- `erro`: código de erro numérico (0 = sem erro). Códigos previstos: 1 = caractere esperado não encontrado (inclui fim de texto), 3 = literal não casou, 4 = sobra de texto em `pc_run`. O código 2 fica reservado e não é emitido. O código é o mínimo viável para "erro com posição"; mensagens textuais ficam para depois.

Convenção de tipo de parser (escrita por extenso, sem alias, pois o alias não foi validado):

```ofs
vein(obsidian, stone) -> PcRes
```

Entrada: texto (`obsidian`) e posição inicial (`stone`). Saída: `PcRes`.

### 2. API pública (prefixo `pc_`)

Todas as assinaturas abaixo são OFS válido no formato usado pelo spike. Status de validação indicado em cada linha.

| Combinador | Assinatura OFS | Validação |
|---|---|---|
| char | `vein pc_char(c: stone) -> vein(obsidian, stone) -> PcRes` | validado (`lit` no spike, `pc_char` em `t02/map.ofs`) |
| literal | `vein pc_literal(s: obsidian) -> vein(obsidian, stone) -> PcRes` | não validado (usa `ofs_str_len` e laço; `ofs_str_len` validado) |
| sequência | `vein pc_seq(a: vein(obsidian, stone) -> PcRes, b: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | validado (`seq` no spike) |
| alternativa | `vein pc_alt(a: vein(obsidian, stone) -> PcRes, b: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | validado (`alt` em `t02/rep.ofs`) |
| zero ou mais | `vein pc_many0(p: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | validado (`many0` em `t02/rep.ofs`) |
| um ou mais | `vein pc_many1(p: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | não validado (mesmo laço de `many0`, com primeira tentativa obrigatória) |
| opcional | `vein pc_opt(p: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | não validado (trivial a partir de `alt` com parser vazio) |
| mapeamento | `vein pc_map(p: vein(obsidian, stone) -> PcRes, f: vein(stone) -> stone) -> vein(obsidian, stone) -> PcRes` | validado (`t02/map.ofs`) |
| lookahead | `vein pc_look(p: vein(obsidian, stone) -> PcRes) -> vein(obsidian, stone) -> PcRes` | validado (`t02/map.ofs`): não avança `pos` |
| executar | `vein pc_run(p: vein(obsidian, stone) -> PcRes, s: obsidian) -> PcRes` | não validado (chamada direta `p(s, 0)` validada no spike) |

Exemplo de uso (formato esperado, ainda não compilado como biblioteca):

```ofs
core main() {
    forge ab = pc_seq(pc_char(97), pc_char(98));
    echo(ab("ab", 0).ok);    // true
}
```

Nota sobre `pc_map`: `f` precisa ter a assinatura exata `vein(stone) -> stone`. Funções com outra aridade ou tipo não servem; `pc_map` não transforma o `pos`.

### 3. Recursão de gramática

Decisão: recursão por veins nomeados que se referenciam no nível de módulo (indireção por nome), não por ponteiros de função guardados em struct.

- Validado: `par` e `impar` se chamam mutuamente (`spike/ex3.ofs`). Para uma gramática, cada não-terminal vira um vein nomeado; a referência cruzada é resolvida pelo nome.
- Para recursão direta (por exemplo, `expr := termo (op expr)?`), um vein pode chamar a si mesmo dentro do geode, desde que o parser seja construído a partir de um vein nomeado e não de um valor capturado que ainda não existe.
- Não é necessário guardar parsers em `Array`. O `Array<Node>` do spike (`ex2.ofs`) prova que a estrutura auto-referente existe, mas não que um `Array` de funções funcione. Essa opção fica como alternativa de reserva.

Ponto em aberto: a forma de montar uma gramática recursiva sem nomear cada não-terminal (combinador de ponto fixo) não foi validada e pode não ser possível sem ponteiros de função. Não entra no escopo mínimo.

### 4. Estrutura de arquivos

Desenho, nenhum arquivo criado além deste ADR:

```
ofs-fase4/
  docs/adr/0001-desenho-pcombinator.md   (este arquivo)
  lib/pcombinator.ofs                    (biblioteca: PcRes e todos os pc_*)
  tests/run.sh                           (roda `ofs run` em cada teste e compara saída, padrão ofs-fase3/tests/run.sh)
  tests/test_pc_basico.ofs               (char, literal, seq, alt)
  tests/test_pc_repeticao.ofs            (many0, many1, opt, recuo de alt)
  tests/test_pc_recursao.ofs             (gramática recursiva via veins nomeados)
  README.md                              (uso, API, limitações)
```

`tests/run.sh` deve exportar PATH com `/home/adam/.local/bin` quando `ofs` não estiver no PATH, e deve sair com código != 0 se qualquer caso falhar. Cada arquivo de teste imprime uma linha `PASS`/`FAIL` por caso, e `run.sh` agrega.

### 5. Plano de testes

Casos mínimos, cada um com entrada e saída esperada:

| Caso | Entrada | Esperado |
|---|---|---|
| char sucesso | `pc_char(97)` em "a", pos 0 | ok=true, pos=1 |
| char falha | `pc_char(97)` em "b", pos 0 | ok=false, pos=0, erro=1 |
| char fim de texto | `pc_char(97)` em "", pos 0 | ok=false, erro=1 (sem ler além do fim) |
| literal sucesso e falha | `pc_literal` "ab" em "abc" e "ac" | true, pos=2; false, pos=0 |
| sequência sucesso e falha | `pc_seq` "ab" em "ab" e "ac" | true, pos=2; false |
| repetição vazia | `pc_many0(pc_char(97))` em "b" | ok=true, pos=0 |
| repetição um ou mais falha | `pc_many1(pc_char(97))` em "b" | ok=false |
| alternativa com recuo | `pc_alt(pc_literal "ab", pc_char 97)` em "ac" | ok=true, pos=1 (a segunda alternativa recomeça de pos 0) |
| opcional | `pc_opt(pc_char(97))` em "b" | ok=true, pos=0 |
| mapeamento | `pc_map(pc_char(97), dobro)` em "a" | ok=true, valor=194 |
| lookahead | `pc_look(pc_char(97))` em "a" | ok=true, pos=0 |
| recursão via indireção | gramática `par`/`impar` ou `lista := "(" lista* ")"` | resultado conhecido para entradas de profundidade 0, 1 e 3 |
| byte fora do intervalo | `pc_char` com posição > comprimento | ok=false, sem leitura fora do texto |

### 6. Consequências

Positivas:
- Um único tipo de resultado (`PcRes`) facilita composição e testes.
- Só escalares e veins nomeados: o subconjunto de OFS já validado.
- A API é plana (prefixo `pc_`), o que evita a colisão com `map`.

Negativas:
- Sem árvore de valores: `valor` é escalar. Um parser de JSON ou de expressão precisa acumular em escalar ou produzir apenas reconhecimento.
- Sem closures: cada combinador fixa a sua função; `pc_map` só aceita `vein(stone) -> stone`.
- Recursão exige um vein nomeado por não-terminal.

### 7. Alternativas consideradas

| Alternativa | Motivo para não adotar agora |
|---|---|
| `strata` para o resultado (variantes ok/erro) | `strata` só tem payload escalar; não cabe `pos` + `valor` + `erro` juntos sem perder informação. Não validado. |
| Ponteiros de função em struct (`monolith Parser { fn: vein(...) }`) | Tipo de função só com assinatura exata e geode captura por valor: não se consegue montar a lista de parsers de forma confiável. Não validado. |
| `Array` de parsers indexado por inteiro | Viável em tese, mas não validado para funções; fica como reserva se a recursão por nome não bastar. |
| Resultado com `valor` textual (obsidian) | Exigiria alocação e o texto termina em NUL. Descartado. |
| Usar o nome `map` para o mapeamento | Colide com a stdlib. Descartado; usa-se `pc_map`. |

## Riscos

| Severidade | Risco | Mitigação |
|---|---|---|
| Alta | Texto NUL: qualquer byte 0 encerra o texto antes do fim real, e o parser lê um texto truncado sem erro. | Documentar a restrição no README; `pc_char` e `pc_literal` tratam o fim do texto pelo comprimento via `ofs_str_len`, não pelo NUL; testes com entrada sem byte 0. |
| Alta | Índice por byte: `pos` avança por byte, não por caractere Unicode; um caractere multibyte ocupa vários passos. | Documentar; a API trabalha só com bytes (`stone` como código de byte). Testes com ASCII. |
| Média | Vazamento de geode em laço: um geode criado dentro de um laço (por exemplo, `pc_many0` construindo parsers a cada iteração) pode acumular memória. | Os parsers são construídos uma vez no nível de módulo ou fora do laço; o laço só chama. A verificação de memória ainda não foi feita: medir com `many0` de 10 mil iterações. |
| Média | Colisão de nomes com palavras reservadas e stdlib (`map`, `seal`, `mine`, `layout`, `intent`, `default`, `core`). | Prefixo `pc_` em toda a API; nenhum nome público é palavra reservada. |
| Média | Ponto-e-vírgula reescrito pelo compilador. | Usar `;` sempre; teste de regressão com um arquivo contendo todas as formas. |
| Média | Assinatura de função exata: `pc_map` e `pc_seq` exigem tipo idêntico; um erro de tipo aparece só na compilação. | Compilar os testes antes de qualquer alteração de assinatura. |
| Baixa | Recursão sem ponto fixo: gramática precisa de um vein nomeado por não-terminal. | Documentado como limitação. |
| Baixa | `ofs_str_char_at` devolve -1 fora do limite; comparar com um `stone` sem guardar o limite gera falso positivo. | `pc_char` checa `i < ofs_str_len(s)` antes de ler. |

## Validação e pendências

- Validado com `ofs run`: sequência, alternativa com recuo, repetição vazia e não vazia, recursão mútua, mapeamento com função como parâmetro, lookahead, `ofs_str_len`.
- Não validado: `pc_literal`, `pc_many1`, `pc_opt`, `pc_run`, alias de tipo, uso de `strata` e de `Array` de funções, consumo de memória em laço.
- Próxima etapa: implementar `lib/pcombinator.ofs` e `tests/run.sh` (etapa de código, fora do escopo de T02).
