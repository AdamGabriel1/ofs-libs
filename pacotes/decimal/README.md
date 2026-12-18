# decimal

Valores monetários como inteiro com escala, sem `float`. `valor = valor / 10^escala`.

- Código: `lib/`. Entrada: `lib/decimal.ofs`.
- Testes: `bash pacotes/decimal/tests/run.sh`.
- Estado: beta. Sem dependências.

## Uso

```
attach {F:lib/decimal.ofs}
forge a: Decimal = decimal.ler("12.34");
forge b: Decimal = decimal.ler("0.66");
forge s: Decimal = decimal.somar(a, b);          // s.ok == true
echo(decimal.formatar(s));                        // 13.00
forge c: Comparacao = decimal.comparar(a, b);     // c.ordem == 1 (a > b)
```

Operações: `ler(texto)`, `de_inteiro(n, escala)`, `formatar(d)`, `somar`, `subtrair`, `multiplicar`, `comparar(a, b) -> Comparacao`.

## Erro

Toda operação devolve `Decimal` com `ok` (bool) e `erro` (texto). Com `ok == false`, `erro` diz o motivo: texto inválido, mais de 18 casas, estouro, escala do produto acima de 18. Sempre confira `ok` antes de usar `valor`. `formatar` de um valor com erro devolve `""`.

## Formato

- `ler` aceita `-12.34`, `+3`, `.5` e `7.`. Não aceita espaço, separador de milhar nem notação `1e3`.
- `formatar` põe o ponto no lugar da escala e completa com zeros: `5` com escala 2 vira `0.05`.

## Escala e estouro

- A escala vai de 0 a 18.
- `somar` e `subtrair` alinham as escalas para a maior, sem arredondar.
- `multiplicar` dá escala `a.escala + b.escala`, sem arredondar; passa de 18, vira erro.
- Toda conta confere o estouro de i64 antes de operar.

## Suposições e limites

- **Largura do inteiro (confirmada):** `stone` é i64, conforme `ofs-ai-kit/docs/LANGUAGE_REFERENCE.md` (tabela de tipos). A mesma seção diz que estouro de inteiro dá a volta sem erro; por isso a biblioteca confere o estouro antes de cada operação.
- `ler` não aceita o mínimo i64 (`-9223372036854775808`); o maior valor lido é `9223372036854775807` em módulo. `formatar` do mínimo funciona.
- `comparar` não arredonda: se alinhar as escalas estourar, devolve `ok == false`.
- Sem divisão, sem arredondamento e sem separador de milhar. Não há moeda nem câmbio.
