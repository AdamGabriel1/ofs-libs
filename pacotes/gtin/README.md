# gtin

Confere códigos de barras de produto, normaliza para 14 dígitos e diz em que país o prefixo foi registrado. Para desenhar o código, use `codigo-barras`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {gtin}`.

```ofs
attach {F:../lib/gtin.ofs}

core main() {
    echo(gtin_valido("7891000315507"));      // true
    echo(gtin_origem("7891000315507"));      // Brasil
    echo(gtin_14("036000291452"));           // 00036000291452
    echo(gtin_caixa("7891000315507", 1));    // 17891000315504
}
```

## API

| Função | O que faz |
|---|---|
| `gtin_dv(base: obsidian) -> stone` | Digito verificador para um codigo ainda sem ele, de qualquer tamanho. -1 se tiver algo alem de digitos. |
| `gtin_valido(s: obsidian) -> bool` | Codigo de 8, 12, 13 ou 14 digitos com o verificador certo? |
| `gtin_14(s: obsidian) -> obsidian` | O codigo com 14 digitos, com zeros a esquerda: a forma certa de guardar e comparar. "" se for invalido. |
| `gtin_caixa(unidade: obsidian, nivel: stone) -> obsidian` | GTIN-14 da caixa que leva varias unidades do produto. `nivel` de 1 a 8 diferencia os tamanhos de caixa. "" se for invalido ou se ja for de caixa. |
| `gtin_origem(s: obsidian) -> obsidian` | Prefixo GS1: onde a empresa registrou o codigo, que pode nao ser onde o produto foi feito. "Uso interno" vale so dentro da loja. "" se for invalido ou sem dono conhecido. |

## Limites

- A origem é de onde a empresa se registrou, não de onde o produto foi feito.
- A tabela de prefixos está no código: prefixos novos da GS1 precisam de versão nova do pacote.

## Testes

```bash
bash pacotes/gtin/tests/run.sh
```

## Dependências

Nenhum outro pacote.
