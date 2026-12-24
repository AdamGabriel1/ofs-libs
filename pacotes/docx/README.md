# docx

Gera documentos `.docx` com títulos, parágrafos, listas e tabelas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {docx}`.

```ofs
attach {F:../lib/docx.ofs}

core main() {
    forge d: Docx = docx_novo("Proposta");
    docx_titulo(d, "Proposta comercial");
    docx_paragrafo(d, "Prezada Ana,\nsegue a proposta combinada.");
    docx_item(d, "Entrega em 10 dias");
    docx_item(d, "Suporte por 1 ano");
    docx_tabela(d, 2, ["Item", "Preço", "Projeto", "R$ 5.000,00"]);
    echo(docx_salva(d, "/tmp/proposta-exemplo.docx"));    // true
}
```

## API

| Função | O que faz |
|---|---|
| `docx_novo(titulo: obsidian = "") -> Docx` | Documento vazio. `titulo` vai nas propriedades do arquivo, nao no texto. |
| `docx_titulo(d: Docx, texto: obsidian, nivel: stone = 1) -> void` | Titulo de nivel 1 a 3. Aparece no painel de navegacao e serve para o sumario do Word. |
| `docx_paragrafo(d: Docx, texto: obsidian, negrito: bool = false) -> void` | Paragrafo. "\n" quebra a linha dentro dele. |
| `docx_item(d: Docx, texto: obsidian, numerada: bool = false) -> void` | Item de lista com marcador ou, com `numerada`, com numero. A numeracao segue por todo o documento. |
| `docx_tabela(d: Docx, colunas: stone, celulas: Array<obsidian>) -> void` | Tabela com `colunas` colunas. As celulas vem em sequencia, linha por linha; a primeira linha e o titulo e se repete em cada pagina. |
| `docx_quebra_pagina(d: Docx) -> void` | Continua em outra pagina. |
| `docx_salva(d: Docx, caminho: obsidian) -> bool` | Grava o arquivo e libera a memoria do documento, que nao pode mais ser usado. false se nao der para gravar. |

Tipos:

```ofs
monolith Docx { titulo: obsidian  corpo: StrBuf }
```

## Limites

- Só gera; não lê nem preenche modelos.
- Sem imagens, cabeçalho, rodapé ou negrito no meio do parágrafo.
- A numeração das listas não recomeça a cada lista.
- Página A4 com margens de 2 cm.
- Uma gravação por vez, porque o módulo `zip` tem estado global.
- Os arquivos foram conferidos quanto à estrutura e ao XML, mas não abertos no Word.

## Testes

```bash
bash pacotes/docx/tests/run.sh
```

## Dependências

- `xml`
