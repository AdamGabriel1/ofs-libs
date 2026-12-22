# declarativo-regras

Regras de negócio escritas em texto, fora do código: `regra "nome" prioridade 10: se condição entao fato = valor`. Uma regra pode ligar outra, e o resultado explica cada mudança.

## Uso

Com o pacote instalado:

```ofs
attach {declarativo_regras}
core main() {
    forge g: Regras = regras_le("regra \"cliente ouro\" prioridade 10: se compras > 5 entao nivel = \"ouro\"\nregra \"desconto\": se nivel = \"ouro\" e total >= 100 entao desconto = total * 0.1\n");
    if (!g.ok) { echo(g.erro); return; }
    forge f: Map<obsidian, RegValor> = regras_fatos();
    f.set("compras", regras_num(8.0));
    f.set("total", regras_num(250.0));
    forge r: RegRes = regras_aplica(g, f);
    cycle (linha in r.trilha) { echo(linha); }     // cliente ouro: nivel = ouro / desconto: desconto = 25
}
```

## O que faz

| Função | O que faz |
|---|---|
| `regras_num(n: crystal) -> RegValor` | Valor numerico. |
| `regras_txt(s: obsidian) -> RegValor` | Valor de texto. |
| `regras_sim(b: bool) -> RegValor` | Valor logico (sim ou nao). |
| `regras_mostra(v: RegValor) -> obsidian` | Texto de um valor. Numero inteiro sai sem ".0"; valor ausente vira "". |
| `regras_le(texto: obsidian) -> Regras` | Le as regras. ok=false traz a linha e o que era esperado. |
| `regras_confere(esquema: Array<SchemaCampo>, f: Map<obsidian, RegValor>) -> obsidian` | Confere os fatos com um esquema do pacote `schema`, antes de aplicar as regras. Devolve "" ou os erros separados por "; ". Fato fora do esquema e erro. |
| `regras_aplica(g: Regras, f: Map<obsidian, RegValor>) -> RegRes` | Aplica as regras aos fatos, mudando `f`. A cada passo age a regra de maior prioridade cuja condicao vale e que ainda nao agiu. `trilha` explica cada mudanca. Com erro numa regra, para nela; o que as anteriores mudaram fica. |
| `regras_fatos() -> Map<obsidian, RegValor>` | Fatos vazios. |
| `regras_fato(f: Map<obsidian, RegValor>, nome: obsidian) -> obsidian` | Valor de um fato em texto, ou "" se nao existe. |

Tipos:

```ofs
monolith RegValor { tipo: stone  num: crystal  txt: obsidian }
monolith RegNo { op: obsidian  a: stone  b: stone  v: RegValor  nome: obsidian  lista: Array<stone> }
monolith RegRegra { nome: obsidian  prioridade: stone  cond: stone  alvos: Array<obsidian>  valores: Array<stone>  linha: stone }
monolith Regras { ok: bool  erro: obsidian  nos: Array<RegNo>  regras: Array<RegRegra>  ordem: Array<stone> }
monolith RegRes { ok: bool  erro: obsidian  aplicadas: Array<obsidian>  trilha: Array<obsidian> }
```

## Notas

- Comparar com um fato que não existe não é erro: a condição apenas não dispara. Use `existe nome` para testar.

## O que não faz

- Cada regra age no máximo uma vez por aplicação: não há laços.
- Um texto entre aspas não aceita aspas dentro.
- Os números são `crystal` (ponto flutuante). Para dinheiro, use centavos.
- `regras_confere` herda os tipos do `schema`: texto, inteiro e booleano. Não há tipo decimal, e `texto` também aceita número.
- Se uma regra falha, o que as anteriores mudaram fica.

Limites de desempenho e concorrência:

- shortcut: depois de cada regra que age, a busca recomeça da primeira, indexar as regras pelos fatos que usam quando forem centenas.

## Estado

0.1.0, canal beta, ainda não publicado no Quarry. Testado no Linux com o `ofs` 3.0.27, em `ofs run` e em binário do `ofs build`.

Decisões de desenho em [docs/adr/0001-desenho.md](docs/adr/0001-desenho.md).

## Testes

```bash
bash pacotes/declarativo-regras/tests/run.sh
```

## Dependências

`schema` (conferência dos fatos).
