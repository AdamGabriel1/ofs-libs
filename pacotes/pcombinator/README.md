# pcombinator

Biblioteca de parser combinators em OFS. Desenho em `docs/adr/0001-desenho-pcombinator.md`.
Pacote publicado no Quarry como `pcombinator` (canal beta, `ofs.claim` nesta pasta).

## Uso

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
`valor` (escalar) e `erro` (0 = sem erro, 1 = falha de casamento de `pc_char`, incluindo fim de texto,
3 = literal, 4 = sobra texto em `pc_run`). O codigo 2 e reservado e nao e emitido.

## API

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

## Testes

```bash
bash pacotes/pcombinator/tests/run.sh   # a partir da raiz; usa `ofs` do PATH
```

`spike/` tem benchmarks e exemplos de uso, nao são testes.

## Limitacoes

- Posicao e por byte, nao por caractere Unicode. A validacao cobre apenas entrada ASCII.
- Texto termina em NUL: o byte 0 nao pode aparecer no conteudo. O fim do texto e `ofs_str_len`.
- Sem arvore de valores: `valor` e escalar.
- `pc_map` aceita somente `vein(stone) -> stone`.
- Recursao exige um vein nomeado por nao-terminal; nao ha combinador de ponto fixo.
- Recursao a esquerda (o nao-terminal chama a si mesmo antes de consumir entrada) estoura a pilha e derruba
  o processo: reescreva como `item (operador item)*` com `pc_many0`.
- Mensagens de erro sao codigos numericos.
