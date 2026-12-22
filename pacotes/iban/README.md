# iban

Validação, montagem e formatação de IBAN (ISO 13616), com tabela de tamanhos por país e conferência mod 97.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {iban}`.

```ofs
attach {F:../lib/iban.ofs}

core main() {
    echo(iban_valido("BR15 0000 0000 0000 1093 2840 814P 2"));   // true
    echo(iban_erro("DE89 3704 0044 0532 0130 01"));              // digitos verificadores nao conferem
    echo(iban_formata(iban_monta("PT", "000201231234567890154"))); // PT50 0002 0123 1234 5678 9015 4
}
```

## API

| Função | O que faz |
|---|---|
| `iban_limpa(s: obsidian) -> obsidian` | Remove espacos e passa para maiusculas. |
| `iban_tamanho(pais: obsidian) -> stone` | Tamanho do IBAN no pais (codigo ISO de duas letras maiusculas), ou 0 se o pais nao estiver na tabela. |
| `iban_erro(s: obsidian) -> obsidian` | Motivo da recusa, ou "" se o IBAN for valido (com ou sem espacos). |
| `iban_valido(s: obsidian) -> bool` | IBAN valido? |
| `iban_monta(pais: obsidian, bban: obsidian) -> obsidian` | Monta o IBAN a partir do pais e do BBAN, calculando os digitos. Vazio se o pais, o tamanho ou um caractere for invalido. |
| `iban_formata(s: obsidian) -> obsidian` | IBAN em grupos de quatro, como se imprime. Vazio se invalido. |

## Limites

- Confere país, tamanho, caracteres e dígitos. Não confere o formato interno do BBAN nem se a conta existe.

## Testes

```bash
bash pacotes/iban/tests/run.sh
```

## Dependências

Nenhum outro pacote.
