# po

Lê e escreve arquivos `.po`, usados por Poedit, Weblate e outros, e escolhe a forma de plural certa de cada idioma.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {po}`.

```ofs
attach {F:../lib/po.ofs}

core main() {
    forge p: Po = po_novo("pt_BR");
    po_poe(p, po_entrada("Save", "Salvar"));
    echo(po_traduz(p, "Save"));                                 // Salvar
    echo(po_traduz(p, "Delete"));                               // Delete: sem traducao, volta o id

    forge lido: Po = po_le("msgid \"%d day\"\nmsgid_plural \"%d days\"\nmsgstr[0] \"%d dia\"\nmsgstr[1] \"%d dias\"\n");
    echo(po_traduz_n(lido, "%d day", "%d days", 3));            // %d dias
    // para o pacote i18n: chame i18n_coloca(cat, "pt", e.id, e.textos[0]) para cada item de p.entradas
}
```

## API

| Função | O que faz |
|---|---|
| `po_novo(idioma: obsidian = "pt_BR", formas: obsidian = "nplurals=2; plural=(n > 1);") -> Po` | Catalogo vazio, para montar com po_poe. |
| `po_forma(p: Po, n: stone) -> stone` | Qual forma de plural usar para `n`, pela expressao do cabecalho. -1 se a expressao for invalida; sem expressao, vale a do ingles (n != 1). |
| `po_poe(p: Po, e: PoEntrada) -> void` | Acrescenta uma entrada, ou troca a que tem o mesmo contexto e id. O id "" e o cabecalho e nao entra por aqui. |
| `po_entrada(id: obsidian, texto: obsidian, contexto: obsidian = "") -> PoEntrada` | Entrada simples para usar com po_poe. |
| `po_le(texto: obsidian) -> Po` | Le o texto de um arquivo .po em UTF-8. Entradas obsoletas (#~) sao puladas. Se ok for false, erro e linha dizem o problema. |
| `po_busca(p: Po, id: obsidian, contexto: obsidian = "") -> PoEntrada` | Entrada com esse id e contexto. Se nao houver, uma entrada vazia (id ""). |
| `po_traduz(p: Po, id: obsidian, contexto: obsidian = "") -> obsidian` | Traducao de `id`. Sem traducao, ou marcada como incerta (fuzzy), devolve o proprio id. |
| `po_traduz_n(p: Po, id: obsidian, plural: obsidian, n: stone, contexto: obsidian = "") -> obsidian` | Traducao na forma de plural certa para `n`. O texto volta com o %d ou outro marcador que tiver: a troca pelo numero e sua. |
| `po_escreve(p: Po) -> obsidian` | O texto do arquivo .po. |

Tipos:

```ofs
monolith PoEntrada { contexto: obsidian  id: obsidian  plural: obsidian  textos: Array<obsidian>  comentarios: Array<obsidian>  incerta: bool }
monolith Po { ok: bool  erro: obsidian  linha: stone  cabecalho: obsidian  formas: obsidian  entradas: Array<PoEntrada>  indice: Map<obsidian, stone> }
```

## Limites

- Só UTF-8: o `charset` do cabeçalho não é conferido.
- Não lê `.mo` nem extrai textos do código-fonte.
- Entradas obsoletas (`#~`) se perdem ao regravar.

## Testes

```bash
bash pacotes/po/tests/run.sh
```

## Dependências

Nenhum outro pacote.
