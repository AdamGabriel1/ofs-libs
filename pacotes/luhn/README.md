# luhn

Algoritmo de Luhn (ISO/IEC 7812-1): validação, dígito verificador, IMEI e ocultação do número para exibição.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {luhn}`.

```ofs
attach {F:../lib/luhn.ofs}

core main() {
    echo(luhn_valido("4111 1111 1111 1111"));    // true
    echo(luhn_completa("7992739871"));           // 79927398713
    echo(luhn_oculta("4111 1111 1111 1111"));    // ************1111
}
```

## API

| Função | O que faz |
|---|---|
| `luhn_limpa(s: obsidian) -> obsidian` | Remove espacos e hifens. Devolve "" se sobrar algo que nao seja digito. |
| `luhn_valido(s: obsidian) -> bool` | O numero (com espacos ou hifens) passa em Luhn? Exige ao menos 2 digitos. |
| `luhn_digito(s: obsidian) -> stone` | Digito verificador para completar o numero; -1 se houver caractere invalido ou texto vazio. |
| `luhn_completa(s: obsidian) -> obsidian` | O numero seguido do seu digito verificador. Vazio se invalido. |
| `luhn_imei(s: obsidian) -> bool` | IMEI valido: 15 digitos que passam em Luhn. |
| `luhn_oculta(s: obsidian) -> obsidian` | Numero com so os 4 ultimos digitos visiveis, para log e recibo ("************1111"). Vazio se nao for um numero de 12 a 19 digitos. |

## Limites

- Passar em Luhn não quer dizer que o cartão existe ou está ativo. Não identifica a bandeira.

## Testes

```bash
bash pacotes/luhn/tests/run.sh
```

## Dependências

Nenhum outro pacote.
