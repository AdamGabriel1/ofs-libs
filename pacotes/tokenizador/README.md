# tokenizador

Divide texto UTF-8 em palavras, números, URLs, e-mails e pontuação, com a posição de cada pedaço. Também separa frases, monta n-gramas, normaliza (minúsculas e sem acento) e reconhece palavras vazias do português.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {tokenizador}`.

```ofs
attach {F:../lib/tokenizador.ofs}

core main() {
    cycle (t in tkz_tokens("Pague R$ 1.234,56 até sexta.")) { echo(t.tipo + ": " + t.texto); }
    cycle (p in tkz_termos("A Ação começou")) { if (!tkz_vazia(p)) { echo(p); } }     // acao, comecou
    echo(ofs_array_len(tkz_frases("O Sr. Souza veio. Ficou pouco.")));                // 2
}
```

## API

| Função | O que faz |
|---|---|
| `tkz_tokens(s: obsidian) -> Array<Token>` | Tokens do texto, na ordem, com posicao e tamanho em bytes. Hifen e apostrofo entre letras ficam na palavra ("guarda-chuva"); ponto e virgula entre digitos ficam no numero ("1.234,56"). |
| `tkz_normaliza(s: obsidian) -> obsidian` | Forma para comparar: minusculas e sem acento nas letras latinas ("Ação" -> "acao"). |
| `tkz_termos(s: obsidian) -> Array<obsidian>` | So as palavras e numeros, normalizados: o que interessa para busca e contagem. |
| `tkz_vazia(p: obsidian) -> bool` | A palavra (ja normalizada) e vazia de conteudo em portugues: artigo, preposicao, pronome, auxiliar comum? |
| `tkz_frases(s: obsidian) -> Array<obsidian>` | Frases do texto, sem os espacos das pontas. Quebra em . ! ? … seguidos de espaco, e em linha em branco; nao quebra depois de abreviaturas comuns (Sr., Dra., etc.) nem de inicial isolada. |
| `tkz_ngramas(termos: Array<obsidian>, n: stone) -> Array<obsidian>` | Sequencias de `n` termos seguidos, separados por espaco. Vazio se n < 1 ou faltarem termos. |

Tipos:

```ofs
monolith Token { tipo: obsidian  texto: obsidian  pos: stone  tam: stone }
```

## Limites

- Não separa escritas sem espaço, como chinês e japonês: a sequência inteira vira uma palavra.
- A separação de frases usa uma lista curta de abreviaturas.

## Testes

```bash
bash pacotes/tokenizador/tests/run.sh
```

## Dependências

Nenhum outro pacote.
