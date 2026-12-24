# grafico

Gráficos simples sem dependências: linhas e barras em SVG, faísca (sparkline) e barras em texto para o terminal.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {grafico}`.

```ofs
attach {F:../lib/grafico.ofs}

core main() {
    echo(graf_faisca([1.0, 5.0, 2.0, 8.0, 3.0]));    // ▁▅▂█▃
    echo(graf_barras_texto(["jan", "fev"], [12.0, 30.0], 20));
    forge g: Grafico = graf_novo("Vendas", ["jan", "fev", "mar"]);
    graf_serie(g, "loja", [12.0, 30.0, 22.0]);
    forge svg: obsidian = graf_linhas(g);            // texto pronto para gravar em vendas.svg
    echo(ofs_str_len(svg) > 0);                      // true
}
```

## API

| Função | O que faz |
|---|---|
| `graf_faisca(v: Array<crystal>) -> obsidian` | Faisca de uma linha: um caractere de altura proporcional por valor. Valores todos iguais saem na altura minima. |
| `graf_barras_texto(rotulos: Array<obsidian>, valores: Array<crystal>, largura: stone = 40) -> obsidian` | Barras horizontais em texto, uma linha por rotulo. A maior barra ocupa `largura` caracteres. Valor negativo e quake. |
| `graf_novo(titulo: obsidian, rotulos: Array<obsidian>, largura: stone = 640, altura: stone = 360) -> Grafico` | Grafico sem series. Medidas em pixels, no minimo 200 x 120. |
| `graf_serie(g: Grafico, nome: obsidian, valores: Array<crystal>) -> void` | Acrescenta uma serie, com um valor por rotulo. |
| `graf_escala(lo: crystal, hi: crystal) -> GrafEscala` | Escala com passo redondo (1, 2 ou 5 vezes potencia de 10) que cobre [lo, hi] em perto de 5 divisoes. |
| `graf_linhas(g: Grafico) -> obsidian` | SVG com uma linha por serie. O eixo vertical se ajusta aos dados e pode nao comecar em zero. |
| `graf_barras(g: Grafico) -> obsidian` | SVG com barras verticais agrupadas por rotulo. O eixo vertical sempre inclui o zero. |

Tipos:

```ofs
monolith GrafSerie { nome: obsidian  valores: Array<crystal> }
monolith Grafico { titulo: obsidian  largura: stone  altura: stone  rotulos: Array<obsidian>  series: Array<GrafSerie> }
monolith GrafEscala { min: crystal  max: crystal  passo: crystal }
```

## Limites

- Sem interação, eixo de tempo, escala logarítmica ou valores ausentes.
- Rótulos longos podem se sobrepor. As cores se repetem a partir da sétima série.

## Testes

```bash
bash pacotes/grafico/tests/run.sh
```

## Dependências

Nenhum outro pacote.
