# numeros-romanos

Conversão entre inteiros (1 a 3999) e algarismos romanos, com validação da forma canônica.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {numeros_romanos}`.

```ofs
attach {F:../lib/numeros_romanos.ofs}

core main() {
    echo(romano_de(2026));            // MMXXVI
    echo(romano_para("MCMXCIV"));     // 1994
    echo(romano_valido("IIII"));      // false
}
```

## API

| Função | O que faz |
|---|---|
| `romano_de(n: stone) -> obsidian` | Inteiro para romano, em maiusculas: 1994 -> "MCMXCIV". Vazio fora de 1..3999. |
| `romano_para(s: obsidian) -> stone` | Romano (maiusculas ou minusculas) para inteiro. 0 se o texto nao for a forma canonica ("IIII", "IC" e "" dao 0). |
| `romano_valido(s: obsidian) -> bool` | O texto e um numero romano canonico entre I e MMMCMXCIX? |

## Limites

- Não aceita formas não canônicas (`IIII`) nem a barra superior para milhares.

## Testes

```bash
bash pacotes/numeros-romanos/tests/run.sh
```

## Dependências

Nenhum outro pacote.
