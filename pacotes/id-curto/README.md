# id-curto

Identificadores curtos para URL: aleatórios, com a fonte do sistema e sem viés, ou a partir de inteiros em Base62.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {id_curto}`.

```ofs
attach {F:../lib/id_curto.ofs}

core main() {
    echo(ofs_str_len(idc_novo()));          // 21
    echo(ofs_str_len(idc_legivel(8)));      // 8
    echo(idc_codifica(123456789));          // 8M0kX
    echo(idc_decodifica("8M0kX"));          // 123456789
}
```

## API

| Função | O que faz |
|---|---|
| `idc_de(alfabeto: obsidian, tam: stone) -> obsidian` | ID aleatorio de `tam` caracteres do alfabeto dado (2 a 256 bytes, sem repeticao). Vazio com alfabeto ou tamanho invalido. |
| `idc_novo(tam: stone = 21) -> obsidian` | ID aleatorio seguro para URL (A-Z a-z 0-9 - _). Com 21 caracteres tem 126 bits, perto de um UUID v4. |
| `idc_legivel(tam: stone) -> obsidian` | ID aleatorio facil de ditar: minusculas e digitos sem 0, 1, i, l e o. Cada caractere vale quase 5 bits. |
| `idc_bits(tam_alfabeto: stone, tam: stone) -> stone` | Bits de aleatoriedade (arredondados para baixo) de um ID com esse alfabeto e tamanho. |
| `idc_codifica(n: stone) -> obsidian` | Inteiro nao negativo em Base62 ("0".."9A".."Za".."z"). Vazio se negativo. Nao esconde o numero: e so uma forma curta. |
| `idc_decodifica(s: obsidian) -> stone` | Inverso de `idc_codifica`. -1 se o texto for vazio, tiver outro caractere, zeros a esquerda ou passar do maior inteiro. |

## Limites

- IDs aleatórios curtos colidem: com 8 caracteres legíveis (39 bits), espere colisão perto de 1 milhão de IDs. Use índice único no banco.
- `idc_codifica` é só uma forma curta do número. Qualquer um decodifica.

## Testes

```bash
bash pacotes/id-curto/tests/run.sh
```

## Dependências

Nenhum outro pacote.
