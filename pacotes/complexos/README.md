# complexos

Números complexos em ponto flutuante: aritmética, forma polar, exponencial, logaritmo, raiz, potência inteira e raízes da equação do segundo grau.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {complexos}`.

```ofs
attach {F:../lib/complexos.ofs}

core main() {
    forge a: Complexo = cpx(3.0, 4.0);
    echo(cpx_mod(a));                                  // 5.0
    echo(cpx_texto(cpx_mul(a, cpx(0.0, 1.0))));        // -4.0+3.0i
    echo(cpx_texto(cpx_raiz(cpx(-4.0, 0.0))));         // 0.0+2.0i
    forge r: CpxRaizes = cpx_bhaskara(1.0, 2.0, 5.0);
    echo(cpx_texto(r.a) + " e " + cpx_texto(r.b));     // -1.0+2.0i e -1.0-2.0i
}
```

## API

| Função | O que faz |
|---|---|
| `cpx(re: crystal, im: crystal) -> Complexo` | re + im*i |
| `cpx_polar(r: crystal, angulo: crystal) -> Complexo` | Forma polar: r * e^(i*angulo), com o angulo em radianos. |
| `cpx_soma(a: Complexo, b: Complexo) -> Complexo` | a + b |
| `cpx_sub(a: Complexo, b: Complexo) -> Complexo` | a - b |
| `cpx_mul(a: Complexo, b: Complexo) -> Complexo` | a * b |
| `cpx_div(a: Complexo, b: Complexo) -> CpxRes` | a / b pelo metodo de Smith (evita estouro intermediario). ok=false se b = 0. |
| `cpx_conj(a: Complexo) -> Complexo` | Conjugado. |
| `cpx_mod(a: Complexo) -> crystal` | Modulo |a|. |
| `cpx_arg(a: Complexo) -> crystal` | Argumento em radianos, em (-pi, pi]. |
| `cpx_exp(a: Complexo) -> Complexo` | e^a |
| `cpx_ln(a: Complexo) -> CpxRes` | Logaritmo natural, ramo principal. ok=false para zero. |
| `cpx_raiz(a: Complexo) -> Complexo` | Raiz quadrada principal (parte real >= 0). |
| `cpx_pot(a: Complexo, n: stone) -> CpxRes` | a^n com n inteiro. ok=false para zero elevado a expoente negativo. |
| `cpx_bhaskara(a: crystal, b: crystal, c: crystal) -> CpxRaizes` | Raizes de a*x^2 + b*x + c = 0, com coeficientes reais e a != 0. `reais` diz se as duas sao reais. |
| `cpx_perto(a: Complexo, b: Complexo, tol: crystal) -> bool` | Diferenca |a - b| <= tol? |
| `cpx_texto(a: Complexo) -> obsidian` | Texto "3.0+4.0i" / "3.0-4.0i". |

Tipos:

```ofs
monolith Complexo { re: crystal  im: crystal }
monolith CpxRes { ok: bool  valor: Complexo }
monolith CpxRaizes { reais: bool  a: Complexo  b: Complexo }
```

## Limites

- `cpx_texto` usa a formatação padrão de `crystal`, que arredonda; não serve para guardar o valor exato.

## Testes

```bash
bash pacotes/complexos/tests/run.sh
```

## Dependências

Nenhum outro pacote. Usa a `libm` do sistema (`claim rift`).
