# matriz

Álgebra linear densa em ponto flutuante: soma, produto, transposta, determinante, inversa e solução de sistemas lineares por Gauss-Jordan com pivô parcial.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {matriz}`.

```ofs
attach {F:../lib/matriz.ofs}

core main() {
    // 2x + y = 3 ; x + 3y = 5
    forge a: Matriz = mat_de(2, 2, [2.0, 1.0, 1.0, 3.0]);
    forge b: Matriz = mat_de(2, 1, [3.0, 5.0]);
    forge x: Matriz = mat_resolve(a, b);
    if (x.ok) { echo(mat_texto(x)); }      // 0.8 e 1.4
    echo(mat_det(a).valor);                // 5
    echo(mat_texto(mat_mul(a, mat_inversa(a))));
}
```

## API

| Função | O que faz |
|---|---|
| `mat_nova(lin: stone, col: stone) -> Matriz` | Matriz lin x col de zeros. ok=false se alguma dimensao for menor que 1. |
| `mat_de(lin: stone, col: stone, dados: Array<crystal>) -> Matriz` | Matriz a partir dos elementos em ordem de linhas. ok=false se a quantidade nao for lin*col. |
| `mat_identidade(n: stone) -> Matriz` | Identidade n x n. |
| `mat_get(m: Matriz, l: stone, c: stone) -> crystal` | Elemento (l, c), base zero. Fora da matriz encerra com quake. |
| `mat_set(m: Matriz, l: stone, c: stone, v: crystal) -> void` | Grava o elemento (l, c), base zero. Fora da matriz encerra com quake. |
| `mat_soma(a: Matriz, b: Matriz) -> Matriz` | a + b |
| `mat_sub(a: Matriz, b: Matriz) -> Matriz` | a - b |
| `mat_escala(a: Matriz, k: crystal) -> Matriz` | k * a |
| `mat_mul(a: Matriz, b: Matriz) -> Matriz` | Produto a * b. ok=false se as colunas de a nao baterem com as linhas de b. |
| `mat_transposta(a: Matriz) -> Matriz` | Transposta. |
| `mat_det(a: Matriz) -> MatNumero` | Determinante. ok=false se a matriz nao for quadrada; singular da 0. |
| `mat_resolve(a: Matriz, b: Matriz) -> Matriz` | Resolve a * x = b (b pode ter varias colunas). ok=false se a for singular ou as dimensoes nao baterem. |
| `mat_inversa(a: Matriz) -> Matriz` | Inversa. ok=false se a matriz nao for quadrada ou for singular. |
| `mat_perto(a: Matriz, b: Matriz, tol: crystal) -> bool` | As duas matrizes tem a mesma dimensao e diferem no maximo tol em cada elemento? |
| `mat_texto(a: Matriz) -> obsidian` | Texto com uma linha por linha da matriz e colunas separadas por espaco. |

Tipos:

```ofs
monolith Matriz { ok: bool  lin: stone  col: stone  d: Array<crystal> }
monolith MatNumero { ok: bool  valor: crystal }
```

## Limites

- Uma matriz é tratada como singular quando o pivô fica abaixo de `n · eps · maior elemento`. Matrizes muito mal condicionadas podem ser recusadas ou perder precisão.
- Sem matrizes esparsas, autovalores ou decomposições expostas.

## Testes

```bash
bash pacotes/matriz/tests/run.sh
```

## Dependências

Nenhum outro pacote.
