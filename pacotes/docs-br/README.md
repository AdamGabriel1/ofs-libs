# docs-br

Validação, cálculo de dígitos verificadores e máscaras de CPF, CNPJ e CEP. O CNPJ alfanumérico, com letras nas 12 primeiras posições, também é aceito.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {docs_br}`.

```ofs
attach {F:../lib/docs_br.ofs}

core main() {
    echo(cpf_valido("529.982.247-25"));        // true
    echo(cpf_formata("52998224725"));          // 529.982.247-25
    echo(cpf_mascara("52998224725"));          // ***.982.247-**
    echo(cnpj_formata("12ABC34501DE35"));      // 12.ABC.345/01DE-35
    echo(cep_formata("01310100"));             // 01310-100
}
```

## API

| Função | O que faz |
|---|---|
| `docsbr_limpa(s: obsidian) -> obsidian` | Remove pontuacao de mascara (ponto, barra, hifen e espaco) e passa letras para maiusculas. |
| `cpf_dv(base: obsidian) -> obsidian` | Os dois digitos verificadores de um CPF a partir dos 9 primeiros digitos. Vazio se a base nao tiver 9 digitos. |
| `cpf_valido(s: obsidian) -> bool` | CPF valido, com ou sem mascara? Recusa sequencias de um digito so (111.111.111-11). |
| `cpf_formata(s: obsidian) -> obsidian` | CPF com mascara 000.000.000-00. Vazio se invalido. |
| `cnpj_dv(base: obsidian) -> obsidian` | Os dois digitos verificadores de um CNPJ a partir das 12 primeiras posicoes (digitos ou letras A-Z). Vazio se a base for invalida. |
| `cnpj_valido(s: obsidian) -> bool` | CNPJ valido, com ou sem mascara, no formato numerico ou alfanumerico? Recusa sequencias de um caractere so. |
| `cnpj_formata(s: obsidian) -> obsidian` | CNPJ com mascara 00.000.000/0000-00. Vazio se invalido. |
| `cep_valido(s: obsidian) -> bool` | CEP com 8 digitos, com ou sem hifen, e diferente de 00000000? CEP nao tem digito verificador. |
| `cep_formata(s: obsidian) -> obsidian` | CEP com mascara 00000-000. Vazio se invalido. |
| `cpf_mascara(s: obsidian) -> obsidian` | CPF com o miolo oculto para exibicao (***.456.789-**). Vazio se invalido. |

## Limites

- Confere só a estrutura. Um número válido pode não existir na Receita ou nos Correios.

## Testes

```bash
bash pacotes/docs-br/tests/run.sh
```

## Dependências

Nenhum outro pacote.
