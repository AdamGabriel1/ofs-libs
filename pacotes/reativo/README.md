# reativo

Fontes, valores derivados e observadores, como numa planilha: mudar uma fonte recalcula só o que depende dela, uma vez e na ordem certa.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {reativo}`.

```ofs
attach {F:../lib/reativo.ofs}

core main() {
    forge r: Reativo<crystal> = re_novo<crystal>(geode (a: crystal, b: crystal) -> bool { return a == b; });
    forge preco: stone = re_fonte<crystal>(r, 10.0);
    forge qtd: stone = re_fonte<crystal>(r, 3.0);
    forge total: stone = re_deriva<crystal>(r, [preco, qtd], geode (v: Array<crystal>) -> crystal { return v[0] * v[1]; });
    re_observa<crystal>(r, total, geode (v: crystal) -> void { echo("total: " + v); });
    re_poe<crystal>(r, qtd, 5.0);        // total: 50.0
    re_poe<crystal>(r, preco, 2.5);      // total: 12.5
}
```

## API

| Função | O que faz |
|---|---|
| `re_novo<T>(igual: vein(T, T) -> bool) -> Reativo<T>` | Grafo vazio. `igual` diz quando um valor novo e o mesmo de antes. |
| `re_fonte<T>(r: Reativo<T>, v: T) -> stone` | Cria uma fonte com valor inicial. Devolve o numero dela. |
| `re_deriva<T>(r: Reativo<T>, deps: Array<stone>, f: vein(Array<T>) -> T) -> stone` | Cria um derivado: `f` recebe os valores de `deps`, na ordem. So pode depender de nos ja criados, por isso nao ha ciclo. Devolve o numero dele. |
| `re_le<T>(r: Reativo<T>, no: stone) -> T` | Valor atual. Dentro de um lote, o derivado ainda mostra o valor de antes. |
| `re_observa<T>(r: Reativo<T>, no: stone, f: vein(T) -> void) -> stone` | Chama `f` com o valor novo sempre que o no mudar. Devolve o numero do observador. |
| `re_para<T>(r: Reativo<T>, obs: stone) -> void` | Desliga um observador. |
| `re_poe<T>(r: Reativo<T>, fonte: stone, v: T) -> void` | Muda uma fonte e atualiza o que depende dela. Chamada por um observador, a mudanca entra na proxima rodada. |
| `re_lote<T>(r: Reativo<T>, f: vein() -> void) -> void` | Faz varias mudancas em `f` com uma atualizacao so no fim. Se `f` lancar erro, o que ja mudou e propagado e o erro segue. |

Tipos:

```ofs
monolith ReNo<T> { valor: Array<T>  deps: Array<stone>  calcula: vein(Array<T>) -> T  derivado: bool }
monolith ReObs<T> { no: stone  avisa: vein(T) -> void  ativo: Array<bool> }
monolith Reativo<T> { nos: Array<ReNo<T>>  obs: Array<ReObs<T>>  igual: vein(T, T) -> bool  sujo: Array<bool>  st: Array<stone> }
```

## Limites

- Todos os valores de um grafo têm o mesmo tipo `T`.
- Cada mudança percorre todos os nós do grafo, mesmo os que não mudam. Uma plume por vez.

## Testes

```bash
bash pacotes/reativo/tests/run.sh
```

## Dependências

Nenhum outro pacote.
