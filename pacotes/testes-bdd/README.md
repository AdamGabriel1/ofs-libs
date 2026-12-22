# testes-bdd

Roda cenários de teste escritos em português, no estilo Gherkin: `Funcionalidade`, `Contexto`, `Cenário`, `Esquema do Cenário` com `Exemplos`, tabelas, textos longos e etiquetas. Cada frase chama uma função sua.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {testes_bdd}`.

```ofs
attach {F:../lib/testes_bdd.ofs}

core main() {
    forge b: Bdd = bdd_novo();
    bdd_passo(b, "que tenho {n} maçãs", geode (c: BddCtx) -> void { c.vars.set("n", "" + bdd_num(c, "n")); });
    bdd_passo(b, "como {n}", geode (c: BddCtx) -> void { c.vars.set("n", "" + (ofs_obsidian_to_stone(c.vars.get("n", "0")) - bdd_num(c, "n"))); });
    bdd_passo(b, "sobram {n}", geode (c: BddCtx) -> void { bdd_igual(c.vars.get("n", ""), bdd_arg(c, "n")); });
    // o texto costuma vir de um arquivo .feature, com fs.read
    bdd_executa(b, "Funcionalidade: Lanche\nCenário: comer\n  Dado que tenho 5 maçãs\n  Quando como 2\n  Então sobram 3\n");
}
```

## API

| Função | O que faz |
|---|---|
| `bdd_novo() -> Bdd` | Conjunto de passos vazio. |
| `bdd_passo(b: Bdd, modelo: obsidian, faz: vein(BddCtx) -> void) -> void` | Liga uma frase-modelo a uma funcao. {nome} na frase captura um valor, sem as aspas em volta: "que tenho {n} itens". A funcao falha o cenario lancando erro (quake ou bdd_igual). |
| `bdd_arg(c: BddCtx, nome: obsidian) -> obsidian` | Valor capturado na frase. Nome que nao esta no modelo e erro (quake). |
| `bdd_num(c: BddCtx, nome: obsidian) -> stone` | Valor capturado, como inteiro. Texto que nao e inteiro falha o cenario. |
| `bdd_igual(obtido: obsidian, esperado: obsidian) -> void` | Falha o cenario se os textos forem diferentes. |
| `bdd_le(s: obsidian) -> BddTexto` | Le um texto de cenarios. O esquema de cenario ja sai repetido, um cenario por linha de exemplo. ok=false traz a linha do erro. |
| `bdd_roda(b: Bdd, texto: obsidian, etiqueta: obsidian = "") -> BddRes` | Roda os cenarios. Com `etiqueta` ("@rapido"), so os que a tem; com "~@lento", so os que nao tem. O relatorio tem uma linha PASS ou FAIL por cenario. Cenario sem passos falha. |
| `bdd_executa(b: Bdd, texto: obsidian, etiqueta: obsidian = "") -> bool` | Roda, imprime o relatorio e o total, e devolve true se tudo passou e ao menos um cenario rodou. Para suites: PASS e FAIL no comeco da linha. |

Tipos:

```ofs
monolith BddPasso { modelo: obsidian  faz: vein(BddCtx) -> void }
monolith BddCtx { vars: Map<obsidian, obsidian>  args: Map<obsidian, obsidian>  tabela: Array<Array<obsidian>>  texto: obsidian }
monolith Bdd { passos: Array<BddPasso> }
monolith BddFrase { palavra: obsidian  frase: obsidian  tabela: Array<Array<obsidian>>  texto: obsidian  linha: stone }
monolith BddCenario { nome: obsidian  etiquetas: Array<obsidian>  frases: Array<BddFrase>  linha: stone }
monolith BddTexto { ok: bool  erro: obsidian  nome: obsidian  cenarios: Array<BddCenario> }
monolith BddRes { ok: bool  erro: obsidian  passaram: stone  falharam: stone  pulados: stone  relatorio: Array<obsidian> }
```

## Limites

- Só palavras-chave em português. `Regra:` não é suportada, e as etiquetas da linha `Funcionalidade` são ignoradas.
- Os cenários rodam em sequência, no mesmo processo.

## Testes

```bash
bash pacotes/testes-bdd/tests/run.sh
```

## Dependências

Nenhum outro pacote.
