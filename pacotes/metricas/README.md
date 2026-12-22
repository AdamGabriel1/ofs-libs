# metricas

Contadores, medidores e histogramas com rótulos, na saída em texto que o Prometheus lê.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {metricas}`.

```ofs
attach {F:../lib/metricas.ofs}

core main() {
    forge m: Metricas = metricas_novo();
    forge pedidos: Metrica = metricas_contador(m, "http_pedidos_total", "Pedidos atendidos", ["metodo"]);
    forge tempo: Metrica = metricas_histograma(m, "http_tempo_segundos", "Tempo por pedido", ["metodo"], [0.1, 0.5, 1.0]);
    metricas_soma(m, pedidos, ["GET"]);
    metricas_observa(m, tempo, ["GET"], 0.23);
    echo(metricas_texto(m));
}
```

## API

| Função | O que faz |
|---|---|
| `metricas_novo() -> Metricas` | Registro vazio. |
| `metricas_contador(m: Metricas, nome: obsidian, ajuda: obsidian, rotulos: Array<obsidian>) -> Metrica` | Registra um contador (so cresce). Por convencao o nome termina em _total. Nome invalido ou repetido e erro de programa (quake). |
| `metricas_medidor(m: Metricas, nome: obsidian, ajuda: obsidian, rotulos: Array<obsidian>) -> Metrica` | Registra um medidor (sobe e desce). |
| `metricas_histograma(m: Metricas, nome: obsidian, ajuda: obsidian, rotulos: Array<obsidian>, faixas: Array<crystal>) -> Metrica` | Registra um histograma com os limites superiores das faixas, em ordem crescente (a faixa +Inf e automatica). |
| `metricas_soma(m: Metricas, x: Metrica, valores: Array<obsidian>, v: crystal = 1.0) -> void` | Soma ao contador ou medidor. `valores` segue a ordem dos rotulos (lista vazia se nao houver). Contador nao aceita valor negativo (quake). |
| `metricas_fixa(m: Metricas, x: Metrica, valores: Array<obsidian>, v: crystal) -> void` | Fixa o valor de um medidor. |
| `metricas_observa(m: Metricas, x: Metrica, valores: Array<obsidian>, v: crystal) -> void` | Registra uma observacao no histograma (ex.: segundos de um pedido). |
| `metricas_texto(m: Metricas) -> obsidian` | Tudo no formato texto do Prometheus. Sirva com Content-Type "text/plain; version=0.0.4". |

Tipos:

```ofs
monolith Metrica { nome: obsidian  tipo: obsidian  ajuda: obsidian  rotulos: Array<obsidian>  faixas: Array<crystal>  series: Map<obsidian, stone>  chaves: Array<obsidian>  valores: Array<crystal>  contagens: Array<Array<stone>> }
monolith Metricas { itens: Array<Metrica>  trava: Clasp }
```

## Limites

- Crie o registro dentro do `core main`, não numa variável global com valor inicial: no binário nativo do `ofs` 3.0.27, a função que inicia uma global não é executada.
- Não abre porta HTTP: sirva o texto com `ofsweb` ou outro servidor.
- Cada combinação de rótulos ocupa memória para sempre. Não use id de usuário ou URL completa como rótulo.

## Testes

```bash
bash pacotes/metricas/tests/run.sh
```

## Dependências

Nenhum outro pacote.
