# genericos

Tipos de uso geral para qualquer `T`: valor opcional, resultado com erro, par, fila de duas pontas, fila de prioridade e conjunto.

## Uso

Com o pacote instalado:

```ofs
attach {genericos}
monolith Tarefa { nome: obsidian  prazo: stone }

vein tarefa(nome: obsidian, prazo: stone) -> Tarefa { forge t: Tarefa; t.nome = nome; t.prazo = prazo; return t; }

core main() {
    forge h: GenHeap<Tarefa> = gen_heap<Tarefa>(geode (a: Tarefa, b: Tarefa) -> bool { return a.prazo < b.prazo; });
    gen_heap_poe<Tarefa>(h, tarefa("relatorio", 5));
    gen_heap_poe<Tarefa>(h, tarefa("backup", 1));
    forge t: GenOpcao<Tarefa> = gen_heap_tira<Tarefa>(h);
    if (t.tem) { echo(t.valor.nome); }      // backup
}
```

## O que faz

| Função | O que faz |
|---|---|
| `gen_tem<T>(v: T) -> GenOpcao<T>` | Opcao com valor. |
| `gen_nada<T>() -> GenOpcao<T>` | Opcao vazia. |
| `gen_ou<T>(o: GenOpcao<T>, padrao: T) -> T` | Valor da opcao, ou `padrao` se vazia. |
| `gen_opcao_mapa<T, U>(o: GenOpcao<T>, f: vein(T) -> U) -> GenOpcao<U>` | Aplica `f` ao valor, se houver. |
| `gen_ok<T>(v: T) -> GenRes<T>` | Resultado que deu certo. |
| `gen_erro<T>(erro: obsidian) -> GenRes<T>` | Resultado com erro. |
| `gen_segue<T, U>(r: GenRes<T>, f: vein(T) -> GenRes<U>) -> GenRes<U>` | Encadeia: se `r` deu certo, chama `f` com o valor; senao repassa o erro. |
| `gen_tenta<T>(f: vein() -> T) -> GenRes<T>` | Executa `f` e transforma erro lancado (quake) em resultado com erro. |
| `gen_par<A, B>(a: A, b: B) -> GenPar<A, B>` | Dois valores juntos. |
| `gen_fila<T>() -> GenFila<T>` | Fila de duas pontas. Serve de fila (poe no fim, tira do comeco) e de pilha (poe e tira do fim). |
| `gen_fila_tamanho<T>(f: GenFila<T>) -> stone` | Quantos itens na fila. |
| `gen_fila_ve<T>(f: GenFila<T>, i: stone) -> T` | Item `i` a partir do comeco. Fora da faixa e erro (quake). |
| `gen_fila_poe<T>(f: GenFila<T>, v: T) -> void` | Poe no fim. |
| `gen_fila_poe_antes<T>(f: GenFila<T>, v: T) -> void` | Poe no comeco. |
| `gen_fila_tira<T>(f: GenFila<T>) -> GenOpcao<T>` | Tira do comeco. Vazia: opcao sem valor. |
| `gen_fila_tira_fim<T>(f: GenFila<T>) -> GenOpcao<T>` | Tira do fim. Vazia: opcao sem valor. |
| `gen_heap<T>(antes: vein(T, T) -> bool) -> GenHeap<T>` | Fila de prioridade: sai primeiro o item que `antes(a, b)` poe na frente. Empate sai em qualquer ordem. |
| `gen_heap_tamanho<T>(h: GenHeap<T>) -> stone` | Quantos itens na fila de prioridade. |
| `gen_heap_poe<T>(h: GenHeap<T>, v: T) -> void` | Inclui um item. |
| `gen_heap_tira<T>(h: GenHeap<T>) -> GenOpcao<T>` | Tira o primeiro da ordem. Vazia: opcao sem valor. |
| `gen_conjunto<T>(chave: vein(T) -> obsidian) -> GenConjunto<T>` | Conjunto. `chave` diz quando dois itens sao iguais. |
| `gen_conjunto_poe<T>(c: GenConjunto<T>, v: T) -> bool` | Inclui. Devolve false se ja estava. |
| `gen_conjunto_tem<T>(c: GenConjunto<T>, v: T) -> bool` | O item esta no conjunto? |
| `gen_conjunto_tira<T>(c: GenConjunto<T>, v: T) -> bool` | Tira o item. Devolve false se nao estava. O ultimo item passa para o lugar dele. |
| `gen_uniao<T>(a: GenConjunto<T>, b: GenConjunto<T>) -> GenConjunto<T>` | Uniao: itens de `a` e de `b`. |
| `gen_cruza<T>(a: GenConjunto<T>, b: GenConjunto<T>, dentro: bool) -> GenConjunto<T>` | Itens de `a` que tambem estao em `b` (dentro = true) ou que nao estao (dentro = false). |

Tipos:

```ofs
monolith GenOpcao<T> { tem: bool  valor: T }
monolith GenRes<T> { ok: bool  valor: T  erro: obsidian }
monolith GenPar<A, B> { a: A  b: B }
monolith GenFila<T> { itens: Array<T>  st: Array<stone> }
monolith GenHeap<T> { itens: Array<T>  antes: vein(T, T) -> bool }
monolith GenConjunto<T> { itens: Array<T>  onde: Map<obsidian, stone>  chave: vein(T) -> obsidian }
```

## O que não faz

- Não há restrição de tipo ("T precisa ser comparável"): quem chama passa a função de ordem ou de chave.
- No conjunto, itens com a mesma chave em texto contam como iguais.
- Na fila de prioridade, empates saem em qualquer ordem.
- Não há trava: não foi testado com várias plumes.

Limites de desempenho e concorrência:

- shortcut: a fila nunca devolve a memória do maior tamanho que já teve, encolher se houver picos grandes em processo longo.

## Estado

0.1.0, canal beta, ainda não publicado no Quarry. Testado no Linux com o `ofs` 3.0.27, em `ofs run` e em binário do `ofs build`.

Decisões de desenho em [docs/adr/0001-desenho.md](docs/adr/0001-desenho.md).

## Testes

```bash
bash pacotes/genericos/tests/run.sh
```

## Dependências

Nenhum outro pacote.
