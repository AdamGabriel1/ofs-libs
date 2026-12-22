# fracoes

Números racionais exatos (`num/den`) sobre inteiros de 64 bits, sempre reduzidos e com denominador positivo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {fracoes}`.

```ofs
attach {F:../lib/fracoes.ofs}

core main() {
    forge a: Fracao = fra_ler("1/3");
    forge b: Fracao = fra_ler("0.25");
    echo(fra_texto(fra_soma(a, b)));       // 7/12
    echo(fra_texto(fra_div(a, b)));        // 4/3
    echo(fra_cmp(a, b));                   // 1
    echo(fra_div(a, fra_nova(0, 1)).ok);   // false
}
```

## API

| Função | O que faz |
|---|---|
| `fra_nova(num: stone, den: stone) -> Fracao` | num/den reduzida. ok=false com den = 0 ou com o menor i64 (que nao tem oposto). |
| `fra_ler(s: obsidian) -> Fracao` | Le "3/4", "-3/4", "5" ou decimal finito "0.125". ok=false para outro formato. |
| `fra_texto(f: Fracao) -> obsidian` | "num/den", ou so "num" quando o denominador e 1. Vazio se ok=false. |
| `fra_soma(a: Fracao, b: Fracao) -> Fracao` | a + b |
| `fra_sub(a: Fracao, b: Fracao) -> Fracao` | a - b |
| `fra_mul(a: Fracao, b: Fracao) -> Fracao` | a * b |
| `fra_div(a: Fracao, b: Fracao) -> Fracao` | a / b. ok=false se b = 0. |
| `fra_pot(a: Fracao, e: stone) -> Fracao` | a^e, com expoente negativo aceito para a != 0. |
| `fra_cmp(a: Fracao, b: Fracao) -> stone` | Compara -1, 0 ou 1 sem multiplicar (nao estoura). Os dois precisam ter ok=true; senao encerra com quake. |
| `fra_crystal(f: Fracao) -> crystal` | Valor aproximado em ponto flutuante. |

Tipos:

```ofs
monolith Fracao { ok: bool  num: stone  den: stone }
```

## Notas

- Erro (`ok = false`) se propaga: uma conta com fração inválida dá fração inválida. Confira só o resultado final.

## Limites

- Numerador e denominador ficam em `stone`. Quando o resultado reduzido não cabe, a função devolve `ok = false`, nunca um valor errado.

## Testes

```bash
bash pacotes/fracoes/tests/run.sh
```

## Dependências

Nenhum outro pacote.
