# tabelas-fiscais

Carrega tabelas fiscais de um CSV e consulta por código, por data de vigência, por hierarquia e por descrição.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {tabelas_fiscais}`.

```ofs
attach {F:../lib/tabelas_fiscais.ofs}

core main() {
    // em um programa, o texto vem de fs.read("ncm.csv")
    forge t: TfTabela = tf_carrega("codigo;descricao\n09;Café, chá e especiarias\n0901.21.00;Café torrado\n");
    echo(tf_acha(t, "0901.21.00").descricao);                 // Café torrado
    forge lista: Array<TfItem> = tf_hierarquia(t, "0901.21.00");
    forge i_x: stone = 0;
    while (i_x < ofs_array_len(lista)) {
        forge x: TfItem = lista[i_x];
        i_x = i_x + 1; echo(x.codigo, " ", x.descricao); }
    echo(cfop_operacao("6.102"));                             // saida interestadual
}
```

## API

| Função | O que faz |
|---|---|
| `tf_codigo(s: obsidian) -> obsidian` | So letras e algarismos: "8471.30.12" vira "84713012". |
| `tf_carrega(texto: obsidian, sep: stone = 59) -> TfTabela` | Le um CSV com as colunas codigo, descricao e, se houver, inicio e fim da vigencia (AAAA-MM-DD, vazio = sem limite). `sep` e o codigo do separador (59 = ;). A primeira linha e o cabecalho. O mesmo codigo pode aparecer em varias linhas, com vigencias diferentes. |
| `tf_acha(t: TfTabela, codigo: obsidian, data: obsidian = "") -> TfItem` | Item com esse codigo, com ou sem pontuacao. Com `data` (AAAA-MM-DD), so vale o que estava vigente nesse dia; sem ela, a primeira linha do codigo. |
| `tf_hierarquia(t: TfTabela, codigo: obsidian) -> Array<TfItem>` | Niveis acima do codigo presentes na tabela, do mais geral ate ele mesmo. Para a NCM 8471.30.12: capitulo 84, posicao 8471 e assim por diante. |
| `tf_busca(t: TfTabela, busca: obsidian, max: stone = 20) -> Array<TfItem>` | Ate `max` itens cuja descricao contem todas as palavras de `busca`, sem diferenciar maiusculas. |
| `cfop_operacao(cfop: obsidian) -> obsidian` | Sentido e alcance da operacao pelo primeiro digito do CFOP: "entrada estadual", "saida interestadual", "saida exterior"... "" se nao for CFOP. |

Tipos:

```ofs
monolith TfItem { achou: bool  codigo: obsidian  descricao: obsidian  inicio: obsidian  fim: obsidian }
monolith TfTabela { ok: bool  erro: obsidian  itens: Array<TfItem>  indice: Map<obsidian, stone> }
```

## Limites

- As tabelas não vêm no pacote: baixe a versão oficial e converta.
- A busca por descrição ignora maiúsculas, mas não acentos.
- O arquivo precisa estar em UTF-8.

## Testes

```bash
bash pacotes/tabelas-fiscais/tests/run.sh
```

## Dependências

- `csv`
