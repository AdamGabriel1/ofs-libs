# bencode

Lê e escreve bencode, inclusive textos com bytes binários.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {bencode}`.

```ofs
attach {F:../lib/bencode.ofs}

core main() {
    forge saida: Array<stone> = [];
    benc_abre_dic(saida);
    benc_poe_texto(saida, "idade"); benc_poe_inteiro(saida, 30);
    benc_poe_texto(saida, "nome"); benc_poe_texto(saida, "Ana");
    benc_fecha(saida);                                       // d5:idadei30e4:nome3:Anae

    forge b: Bencode = benc_le(saida);
    echo(benc_texto(b, benc_pega(b, 0, "nome")));            // Ana
    echo(benc_inteiro(b, benc_pega(b, 0, "idade")));         // 30
}
```

## API

| Função | O que faz |
|---|---|
| `benc_le(dados: Array<stone>) -> Bencode` | Le os bytes. Se ok for false, erro e posicao dizem o problema. Bytes sobrando depois do valor sao erro. |
| `benc_bytes_de(s: obsidian) -> Array<stone>` | Bytes de um texto. |
| `benc_arquivo(caminho: obsidian) -> Array<stone>` | Bytes de um arquivo; lista vazia se nao der para abrir. |
| `benc_pega(b: Bencode, no: stone, chave: obsidian) -> stone` | Valor da chave em um dicionario; -1 se nao houver ou se o no nao for um dicionario. |
| `benc_filhos(b: Bencode, no: stone) -> Array<stone>` | Filhos de uma lista ou de um dicionario, na ordem. A chave de cada um esta em b.chave. |
| `benc_texto(b: Bencode, no: stone) -> obsidian` | O no como texto; para no primeiro byte 0. "" se nao for texto. |
| `benc_inteiro(b: Bencode, no: stone, padrao: stone = 0) -> stone` | O no como inteiro; `padrao` se nao for um. |
| `benc_bytes(b: Bencode, no: stone) -> Array<stone>` | Bytes do no como estao nos dados. Em texto, so o conteudo. |
| `benc_poe_inteiro(saida: Array<stone>, v: stone) -> void` | Escreve um inteiro no fim de `saida`. |
| `benc_poe_texto(saida: Array<stone>, s: obsidian) -> void` | Escreve um texto no fim de `saida`. Serve tambem para as chaves. |
| `benc_poe_bytes(saida: Array<stone>, b: Array<stone>) -> void` | Escreve bytes quaisquer no fim de `saida`. |
| `benc_abre_lista(saida: Array<stone>) -> void` | Abre uma lista. Feche com benc_fecha. |
| `benc_abre_dic(saida: Array<stone>) -> void` | Abre um dicionario: depois dele, alterne chave e valor, com as chaves em ordem alfabetica, como o formato exige. Feche com benc_fecha. |
| `benc_fecha(saida: Array<stone>) -> void` | Fecha a lista ou o dicionario aberto por ultimo. |

Tipos:

```ofs
monolith Bencode { ok: bool  erro: obsidian  posicao: stone  dados: Array<stone>  tipo: Array<stone>  num: Array<stone>  ini: Array<stone>  fim: Array<stone>  chave: Array<obsidian>  filho: Array<stone>  irmao: Array<stone> }
```

## Limites

- `benc_poe_*` não confere a ordem das chaves do dicionário nem se tudo foi fechado: confira com `benc_le`.
- A leitura aceita chaves fora de ordem.
- Inteiros de até 18 dígitos.
- Cada byte ocupa 8 na memória.

## Testes

```bash
bash pacotes/bencode/tests/run.sh
```

## Dependências

Nenhum outro pacote.
