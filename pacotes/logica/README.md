# logica

Programação em lógica dentro do OFS: você declara fatos e regras em sintaxe parecida com a do Prolog e faz consultas. Tem listas, contas inteiras, negação por falha e corte.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {logica}`.

```ofs
attach {F:../lib/logica.ofs}

attach {map}

core main() {
    forge l: Logica = logica_nova();
    forge erro: obsidian = logica_le(l, "pai(joao, maria). pai(maria, ana). avo(X, Z) :- pai(X, Y), pai(Y, Z).");
    if (erro != "") { echo(erro); return; }
    forge r: LogRes = logica_consulta(l, "avo(Quem, Neto)");
    forge i: stone = 0;
    while (i < ofs_array_len(r.solucoes)) {
        forge m: Map<obsidian, obsidian> = r.solucoes[i];
        echo(m.get("Quem", "") + " -> " + m.get("Neto", ""));      // joao -> ana
        i = i + 1;
    }
}
```

## API

| Função | O que faz |
|---|---|
| `logica_nova() -> Logica` | Programa vazio. |
| `logica_le(l: Logica, texto: obsidian) -> obsidian` | Le fatos e regras, cada um terminado por ponto, e acrescenta ao programa. "%" comeca comentario. Devolve "" ou o erro com a linha; com erro, nada e acrescentado. |
| `logica_texto(l: Logica, t: stone) -> obsidian` | Texto de um termo, com listas entre colchetes. |
| `logica_consulta(l: Logica, consulta: obsidian, max: stone = 1000, max_passos: stone = 1000000) -> LogRes` | Consulta, como "avo(X, Y), nao pai(Y, _)". Cada solucao e um mapa de variavel para texto; sem variaveis, uma solucao vazia quer dizer "sim". Para em `max` solucoes (`cortado` avisa) ou com erro em `max_passos` passos. |
| `logica_vale(l: Logica, consulta: obsidian) -> bool` | A consulta tem ao menos uma solucao? Erro na consulta e lancado (quake). |

Tipos:

```ofs
monolith Logica { tipo: Array<stone>  nome: Array<obsidian>  num: Array<stone>  args: Array<Array<stone>>  liga: Array<stone>  cab: Array<stone>  corpo: Array<Array<stone>>  nvars: Array<stone>  porpred: Map<obsidian, stone>  clausulas: Array<Array<stone>>  trilha: Array<stone> }
monolith LogRes { ok: bool  erro: obsidian  solucoes: Array<Map<obsidian, obsidian>>  cortado: bool }
monolith _LogLe { s: obsidian  p: stone  erro: obsidian  vars: Map<obsidian, stone>  nomes: Array<obsidian>  ids: Array<stone> }
```

## Notas

- A busca é em profundidade, na ordem em que as cláusulas foram escritas, como no Prolog. `max_passos` impede consultas sem fim.

## Limites

- É um subconjunto do Prolog: não há `assert`, operadores próprios, textos, `;` (ou) nem entrada e saída. Escreva o "ou" com duas cláusulas.
- A unificação não confere se uma variável aparece dentro do próprio valor (`X = f(X)`), e mostrar um termo desses não termina.
- As contas usam inteiros de 64 bits, sem aviso de estouro.

## Testes

```bash
bash pacotes/logica/tests/run.sh
```

## Dependências

Nenhum outro pacote.
