# plural-pt

Plural e singular de substantivos e adjetivos do português, por regras e uma lista de exceções, e contagem com a forma certa ("1 item", "3 itens").

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {plural_pt}`.

```ofs
attach {F:../lib/plural_pt.ofs}

core main() {
    echo(plural_pt("alemão"));                     // alemães
    echo(singular_pt("papéis"));                   // papel
    echo(plural_conta(3, "alteração"));            // 3 alterações
    echo(plural_conta(2, "pé de moleque", "pés de moleque"));
}
```

## API

| Função | O que faz |
|---|---|
| `plural_pt(palavra: obsidian) -> obsidian` | Plural de uma palavra no singular: "pão" -> "pães", "papel" -> "papéis". Em nome composto com hifen ou espaco, so o ultimo elemento varia. |
| `singular_pt(palavra: obsidian) -> obsidian` | Singular de uma palavra no plural, por aproximacao: "papéis" -> "papel", "flores" -> "flor". O portugues e ambiguo aqui; veja os limites. |
| `plural_conta(n: stone, singular: obsidian, plural: obsidian = "") -> obsidian` | Numero com a palavra na forma certa: "1 item", "3 itens", "0 itens". Passe `plural` quando a regra nao servir. |

## Limites

- Sem dicionário. Em nomes compostos só o último elemento varia: para "guarda-civil" passe o plural em `plural_conta`.
- O singular é aproximado. Palavras como "fáceis" e "estáveis" seguem o padrão mais comum da terminação.

## Testes

```bash
bash pacotes/plural-pt/tests/run.sh
```

## Dependências

Nenhum outro pacote.
