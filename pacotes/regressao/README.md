# regressao

Ajusta uma reta, ou uma combinação de várias variáveis, aos seus dados e prevê valores novos.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {regressao}`.

```ofs
attach {F:../lib/regressao.ofs}

core main() {
    // metros quadrados e aluguel
    forge r: Regressao = reg_reta([40.0, 50.0, 60.0, 80.0], [1000.0, 1200.0, 1400.0, 1800.0]);
    echo(reg_preve(r, [70.0]) as stone);    // 1600
}
```

## API

| Função | O que faz |
|---|---|
| `reg_reta(x: Array<crystal>, y: Array<crystal>) -> Regressao` | Ajusta y = coef[0] + coef[1] * x. |
| `reg_multipla(x: Array<crystal>, vars: stone, y: Array<crystal>) -> Regressao` | Ajusta y = coef[0] + coef[1] * x1 + ... com `vars` variaveis. `x` tem as linhas uma depois da outra: [x1, x2, x1, x2, ...]. |
| `reg_preve(r: Regressao, x: Array<crystal>) -> crystal` | Valor previsto para as variaveis `x`. O ajuste precisa ter dado certo e `x` ter uma entrada por variavel; fora disso e erro de programa. |

Tipos:

```ofs
monolith Regressao { ok: bool  erro: obsidian  coef: Array<crystal>  r2: crystal }
```

## Limites

- Só modelos lineares nos coeficientes. Para um polinômio, passe x, x² e x³ como variáveis.
- Variáveis quase iguais entre si são recusadas.

## Testes

```bash
bash pacotes/regressao/tests/run.sh
```

## Dependências

Nenhum outro pacote.
