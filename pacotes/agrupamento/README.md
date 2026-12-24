# agrupamento

Divide pontos em `k` grupos por proximidade (k-means): perfis de clientes, cores de imagem, regiões.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {agrupamento}`.

```ofs
attach {F:../lib/agrupamento.ofs}

core main() {
    // idade e gasto mensal de quatro clientes
    forge r: KmRes = km_agrupa([20.0, 100.0, 22.0, 120.0, 60.0, 900.0, 58.0, 870.0], 2, 2);
    echo(r.grupo[0] == r.grupo[1]);                      // true
    echo(r.grupo[0] == r.grupo[2]);                      // false
    echo(km_classifica(r, [25.0, 90.0], 2) == r.grupo[0]);  // true
}
```

## API

| Função | O que faz |
|---|---|
| `km_agrupa(dados: Array<crystal>, dim: stone, k: stone, max: stone = 100) -> KmRes` | Agrupa em `k` grupos. `grupo[i]` e o grupo do ponto i, `centros` tem os k centros (dim numeros cada) e `soma` e a soma das distancias ao quadrado ate o centro. Os centros comecam no primeiro ponto e nos mais distantes dos ja escolhidos. Para quando ninguem muda de grupo ou depois de `max` voltas. |
| `km_classifica(r: KmRes, ponto: Array<crystal>, dim: stone) -> stone` | Grupo do centro mais proximo de um ponto novo, ou -1 se o ponto nao tiver `dim` numeros. |

Tipos:

```ofs
monolith KmRes { ok: bool  erro: obsidian  grupo: Array<stone>  centros: Array<crystal>  soma: crystal  voltas: stone }
```

## Limites

- Acha um agrupamento bom, não necessariamente o melhor possível.
- Variáveis em escalas muito diferentes pesam de forma desigual: normalize antes.
- Um ponto muito isolado tende a virar um grupo sozinho.

## Testes

```bash
bash pacotes/agrupamento/tests/run.sh
```

## Dependências

Nenhum outro pacote.
