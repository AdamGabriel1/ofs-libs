# placa

Valida placas de veículos, converte entre o modelo antigo e o Mercosul e confere o RENAVAM.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {placa}`.

```ofs
attach {F:../lib/placa.ofs}

core main() {
    echo(placa_tipo("abc-1234"));                    // antiga
    echo(placa_mercosul("abc-1234"));                // ABC1C34
    echo(placa_mesma("ABC-1234", "ABC1C34"));        // true
    echo(renavam_valido("00639884962"));             // true
}
```

## API

| Função | O que faz |
|---|---|
| `placa_limpa(s: obsidian) -> obsidian` | Placa em maiusculas, sem traco nem espaco. |
| `placa_tipo(s: obsidian) -> obsidian` | "antiga" (ABC-1234), "mercosul" (ABC1D23) ou "" se nao for placa. |
| `placa_valida(s: obsidian) -> bool` | E uma placa brasileira de qualquer um dos dois modelos? |
| `placa_mercosul(s: obsidian) -> obsidian` | A mesma placa no modelo Mercosul: o segundo algarismo vira letra (0 = A ... 9 = J). "" se nao for placa. |
| `placa_antiga(s: obsidian) -> obsidian` | A placa antiga equivalente, com traco. "" se nao for placa ou se for uma Mercosul nova, com letra depois de J, que nunca teve versao antiga. |
| `placa_mesma(a: obsidian, b: obsidian) -> bool` | As duas escritas sao do mesmo veiculo? ABC-1234 e ABC1C34 sao. |
| `renavam_valido(s: obsidian) -> bool` | RENAVAM valido? Aceita os antigos, de 9 digitos, que levam zeros a esquerda. |

## Limites

- Não consulta o Detran.
- A cor e a categoria da placa não fazem parte do número.

## Testes

```bash
bash pacotes/placa/tests/run.sh
```

## Dependências

Nenhum outro pacote.
