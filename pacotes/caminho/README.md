# caminho

Manipulacao de caminhos como texto para stone. Separador sempre `/`.

Nao consulta o disco: nao verifica existencia nem resolve links simbolicos. Caminhos Windows (`C:\`, barras invertidas, UNC) nao sao tratados.

## Funcoes

| Funcao | Exemplo | Resultado |
|---|---|---|
| `caminho_junta(a, b)` | `("a/", "/b")` | `"a/b"` |
| `caminho_normaliza(p)` | `"./a//b/../c/"` | `"a/c"` |
| `caminho_eh_absoluto(p)` | `"/a"` | `true` |
| `caminho_dir(p)` | `"a/b/c.txt"` | `"a/b"` |
| `caminho_arquivo(p)` | `"a/b/c.txt"` | `"c.txt"` |
| `caminho_nome(p)` | `"a/b/c.tar.gz"` | `"c.tar"` |
| `caminho_extensao(p)` | `"a/b/c.tar.gz"` | `"gz"` |

Regras da normalizacao: remove `.`, segmentos vazios (barras duplicadas e final) e resolve `..`. Em caminho absoluto, `..` acima da raiz some. Em relativo sem o que desfazer, `..` fica. Vazio relativo vira `.`.

`caminho_dir` nao normaliza: `caminho_dir("a//b")` devolve `"a/"`. Normalize antes com `caminho_normaliza` se precisar.

Extensao: so conta o ultimo ponto do nome. Ponto inicial (`.bashrc`) nao e extensao.

## Uso

```
attach {F:caminho/lib/caminho.ofs}
core main() {
    echo(caminho_junta("src", "a/b.ofs"));   // src/a/b.ofs
}
```

## Testes

```
bash pacotes/caminho/tests/run.sh
```

## Decisoes

Ver `docs/adr/0001-escopo.md`.
