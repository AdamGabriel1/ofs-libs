# sequencia-hash

Hash rolante de Rabin-Karp: busca de vários padrões em uma passada por tamanho, maior trecho repetido e maior trecho comum entre dois textos. Toda coincidência de hash é conferida byte a byte.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {sequencia_hash}`.

```ofs
attach {F:../lib/sequencia_hash.ofs}

core main() {
    forge texto: obsidian = "o rato roeu a roupa do rei";
    cycle (a in seq_busca(texto, ["ro", "rei"])) { echo("padrao " + a.padrao + " na posicao " + a.pos); }
    forge t: SeqTrecho = seq_maior_comum("processamento", "processador");
    echo(ofs_str_substr("processamento", t.pos_a, t.tam));     // processa
}
```

## API

| Função | O que faz |
|---|---|
| `seq_hash(s: obsidian, pos: stone, tam: stone) -> stone` | Hash dos `tam` bytes de s a partir de `pos` (0 a 2^31-2). -1 se o trecho sair do texto. |
| `seq_rola(s: obsidian, h: stone, pos: stone, tam: stone, pot: stone) -> stone` | Passa a janela de `tam` bytes para a posicao seguinte: recebe o hash em `pos`, devolve o de `pos + 1`. `pot` vem de seq_potencia(tam). |
| `seq_potencia(tam: stone) -> stone` | Potencia usada por `seq_rola` para janelas de `tam` bytes. |
| `seq_busca(s: obsidian, padroes: Array<obsidian>) -> Array<SeqAchado>` | Todas as ocorrencias (inclusive sobrepostas) de cada padrao em `s`, em ordem de posicao dentro de cada tamanho de padrao. Padrao vazio e ignorado. |
| `seq_primeiro(s: obsidian, p: obsidian) -> stone` | Posicao da primeira ocorrencia de `p` em `s`, ou -1. Padrao vazio da 0. |
| `seq_maior_comum(a: obsidian, b: obsidian) -> SeqTrecho` | Maior trecho que aparece nos dois textos. tam=0 e posicoes -1 se nao houver nenhum. |
| `seq_maior_repetido(s: obsidian) -> SeqTrecho` | Maior trecho que aparece duas vezes no mesmo texto (as ocorrencias podem se sobrepor; pos_a < pos_b). |

Tipos:

```ofs
monolith SeqAchado { padrao: stone  pos: stone }
monolith SeqTrecho { pos_a: stone  pos_b: stone  tam: stone }
```

## Limites

- Posições em bytes, não em caracteres. O maior trecho comum pode começar no meio de um caractere acentuado.
- A base do hash é fixa: textos montados de propósito podem deixar a busca lenta, mas não errada.

## Testes

```bash
bash pacotes/sequencia-hash/tests/run.sh
```

## Dependências

Nenhum outro pacote.
