# bigint

Inteiros de precisão arbitrária com sinal, em OFS puro. Soma, subtração, multiplicação, divisão com resto, potência, potência modular e mdc.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {bigint}`.

```ofs
attach {F:../lib/bigint.ofs}

core main() {
    forge a: BigLido = big_ler("123456789012345678901234567890");
    if (!a.ok) { echo("numero invalido"); return; }
    echo(big_texto(big_mul(a.valor, big_de(1000))));
    echo(big_texto(big_pot(big_de(2), 128)));
    forge d: BigDiv = big_divmod(a.valor, big_de(97));
    echo(big_texto(d.quociente) + " resto " + big_texto(d.resto));
}
```

## API

| Função | O que faz |
|---|---|
| `big_de(n: stone) -> BigInt` | Converte um stone, inclusive o menor i64. |
| `big_ler(s: obsidian) -> BigLido` | Le decimal com sinal opcional ("-123"). ok=false se vazio ou com outro caractere. |
| `big_texto(a: BigInt) -> obsidian` | Texto decimal, sem zeros a esquerda. |
| `big_cmp(a: BigInt, b: BigInt) -> stone` | Compara: -1, 0 ou 1. |
| `big_igual(a: BigInt, b: BigInt) -> bool` | a tem o mesmo valor que b? |
| `big_zero(a: BigInt) -> bool` | a e zero? |
| `big_neg(a: BigInt) -> BigInt` | -a |
| `big_abs(a: BigInt) -> BigInt` | |a| |
| `big_soma(a: BigInt, b: BigInt) -> BigInt` | a + b |
| `big_sub(a: BigInt, b: BigInt) -> BigInt` | a - b |
| `big_mul(a: BigInt, b: BigInt) -> BigInt` | a * b (multiplicacao escolar, O(n*m)). |
| `big_divmod(a: BigInt, b: BigInt) -> BigDiv` | Divisao truncada para zero (como em stone): a = quociente*b + resto, resto com o sinal de a. ok=false se b = 0. |
| `big_pot(base: BigInt, e: stone) -> BigInt` | base^e com e >= 0. Expoente negativo encerra com quake (o resultado nao seria inteiro). |
| `big_potmod(base: BigInt, e: BigInt, m: BigInt) -> BigLido` | base^e mod m, em 0..m-1. ok=false se m <= 0 ou e < 0. Nao e tempo constante: nao use com segredo. |
| `big_mdc(a: BigInt, b: BigInt) -> BigInt` | Maximo divisor comum, sempre >= 0. |
| `big_cabe(a: BigInt) -> bool` | O valor cabe em stone (i64)? |
| `big_stone(a: BigInt) -> stone` | Converte para stone. Encerra com quake se nao couber: confira antes com big_cabe. |

Tipos:

```ofs
monolith BigInt { neg: bool  d: Array<stone> }
monolith BigLido { ok: bool  valor: BigInt }
monolith BigDiv { ok: bool  quociente: BigInt  resto: BigInt }
```

## Notas

- A divisão trunca para zero e o resto tem o sinal do dividendo, como `/` e `%` em `stone`.

## Limites

- Multiplicação escolar, O(n·m). Serve bem para centenas de dígitos; não há Karatsuba nem FFT.
- Nenhuma operação é de tempo constante. Não use `big_potmod` com chaves ou expoentes secretos.

## Testes

```bash
bash pacotes/bigint/tests/run.sh
```

## Dependências

Nenhum outro pacote.
