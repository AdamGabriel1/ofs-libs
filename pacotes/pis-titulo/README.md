# pis-titulo

Confere os dígitos verificadores do PIS/PASEP/NIT/NIS e do título de eleitor, e diz a UF do título.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {pis_titulo}`.

```ofs
attach {F:../lib/pis_titulo.ofs}

core main() {
    echo(pis_formata("17033259504"));        // 170.33259.50-4
    echo(titulo_valido("102385010671"));     // true
    echo(titulo_uf("102385010671"));         // PR
}
```

## API

| Função | O que faz |
|---|---|
| `pis_valido(s: obsidian) -> bool` | PIS, PASEP, NIT ou NIS valido? Com ou sem pontuacao. |
| `pis_formata(s: obsidian) -> obsidian` | PIS no formato 000.00000.00-0. "" se for invalido. |
| `titulo_valido(s: obsidian) -> bool` | Titulo de eleitor valido? Aceita sem os zeros a esquerda. |
| `titulo_uf(s: obsidian) -> obsidian` | UF do titulo pela sigla; "ZZ" para o exterior e "" se for invalido. |

## Limites

- Só confere os dígitos; não consulta a Caixa nem o TSE.
- Títulos antigos de SP e MG com 13 dígitos não são aceitos.

## Testes

```bash
bash pacotes/pis-titulo/tests/run.sh
```

## Dependências

Nenhum outro pacote.
