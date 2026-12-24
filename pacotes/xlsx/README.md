# xlsx

Gera planilhas `.xlsx` de verdade, com datas que ordenam, valores em reais e fórmulas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {xlsx}`.

```ofs
attach {F:../lib/xlsx.ofs}

core main() {
    forge x: Xlsx = xlsx_nova();
    xlsx_aba(x, "Vendas", [25, 14, 12]);
    xlsx_linha(x, [xlsx_titulo("Produto"), xlsx_titulo("Valor"), xlsx_titulo("Data")]);
    xlsx_linha(x, [xlsx_t("Café"), xlsx_r(1990), xlsx_d("2024-03-05")]);
    xlsx_linha(x, [xlsx_t("Pão"), xlsx_r(850), xlsx_d("2024-03-06")]);
    xlsx_linha(x, [xlsx_t("Total"), xlsx_f("SUM(B2:B3)", true)]);
    echo(xlsx_salva(x, "/tmp/vendas-exemplo.xlsx"));    // true
}
```

## API

| Função | O que faz |
|---|---|
| `xlsx_t(s: obsidian) -> XlsxCelula` | Texto. Fica sempre texto: "=1+1" vindo de um usuario nao vira formula. O Excel aceita ate 32767 caracteres. |
| `xlsx_titulo(s: obsidian) -> XlsxCelula` | Texto em negrito, para a linha de titulos. |
| `xlsx_i(n: stone) -> XlsxCelula` | Numero inteiro. O Excel guarda 15 digitos: para codigos e documentos longos, use xlsx_t. |
| `xlsx_n(x: crystal) -> XlsxCelula` | Numero com casas decimais. |
| `xlsx_r(centavos: stone) -> XlsxCelula` | Valor em reais a partir dos centavos. |
| `xlsx_d(data: obsidian) -> XlsxCelula` | Data no formato AAAA-MM-DD, a partir de 1900-03-01. Vira data de verdade, que ordena e filtra. |
| `xlsx_f(formula: obsidian, reais: bool = false) -> XlsxCelula` | Formula, com nomes de funcao em ingles e virgula entre argumentos: xlsx_f("SUM(B2:B9)"). E calculada quando a planilha e aberta. `reais` formata como dinheiro. |
| `xlsx_v() -> XlsxCelula` | Celula vazia. |
| `xlsx_nova() -> Xlsx` | Planilha sem abas. |
| `xlsx_aba(x: Xlsx, nome: obsidian, larguras: Array<stone>) -> void` | Comeca uma aba; as linhas seguintes vao para ela. `larguras` sao as das colunas, em caracteres; [] usa a padrao. Nome invalido ou repetido e erro de programa. |
| `xlsx_coluna(i: stone) -> obsidian` | Letras da coluna, contando de 0: 0 e A, 26 e AA. |
| `xlsx_linha(x: Xlsx, celulas: Array<XlsxCelula>) -> stone` | Acrescenta uma linha na ultima aba e devolve o numero dela, contando de 1 como nas formulas. |
| `xlsx_salva(x: Xlsx, caminho: obsidian) -> bool` | Grava o arquivo e libera a memoria da planilha, que nao pode mais ser usada. false se nao der para gravar. |

Tipos:

```ofs
monolith XlsxCelula { tipo: obsidian  valor: obsidian  estilo: stone }
monolith XlsxAba { nome: obsidian  linhas: stone  larguras: Array<stone>  corpo: StrBuf }
monolith Xlsx { abas: Array<XlsxAba> }
```

## Limites

- Só gera; não lê nem altera planilhas existentes.
- Sem gráficos, imagens, células mescladas ou cores.
- As fórmulas não têm resultado gravado: programas que não recalculam ao abrir mostram a célula vazia.
- A planilha é montada na memória. Uma gravação por vez, porque o módulo `zip` tem estado global.
- Os arquivos foram conferidos quanto à estrutura e ao XML, mas não abertos no Excel.

## Testes

```bash
bash pacotes/xlsx/tests/run.sh
```

## Dependências

- `xml`
