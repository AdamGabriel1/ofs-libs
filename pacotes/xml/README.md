# xml

Parser XML mínimo e escrita de árvore com escape.

- Código: `lib/`. Entrada: `lib/xml.ofs`.
- Testes: `bash pacotes/xml/tests/run.sh`.
- Estado: beta, ainda não publicado no registro.

## Uso

    attach {F:lib/xml.ofs}
    forge d: Xml = xml_parse("<a t='1'>oi &amp; tchau</a>");
    if (d.ok) { echo(xml_escreve(d)); } else { echo(d.erro); }   // d.linha e d.coluna dão a posição

Escrita:

    forge d: Xml = xml_nova();
    forge raiz: stone = xml_elemento(d, -1, "n");
    xml_atributo(d, raiz, "v", "a<b");
    xml_texto(d, raiz, "x & y");
    echo(xml_escreve(d));    // <n v='a&lt;b'>x &amp; y</n>

`xml_parse` devolve sempre um `Xml`. Com erro, `d.ok` é `false`, e `d.erro`, `d.linha` e `d.coluna` (1-based, em bytes) dizem onde parou.

Os nós são ids inteiros em arrays paralelos (`d.tipo`, `d.nome`, `d.texto`, `d.pai`, `d.adono`, `d.anome`, `d.avalor`). A raiz é o nó 0. `tipo` 0 é elemento, 1 é texto.

Entidades aceitas: `&lt;` `&gt;` `&amp;` `&quot;` `&apos;`. Outra entidade é erro. Na escrita, `& < > " '` são escapados, e atributos saem entre aspas simples.

Declaração `<?...?>` e comentários `<!-- -->` são ignorados. Texto só com espaços entre elementos é descartado.

## Não faz

- DTD (`<!DOCTYPE>`), CDATA e entidades definidas no documento: erro.
- Namespaces: `prefixo:nome` é só um nome, sem significado.
- Validação de schema, XPath, DOM com busca por nome.
- Entidades numéricas (`&#65;`): erro.
- Texto em UTF-8 é tratado como bytes; a posição de coluna conta bytes.
- Não emite a declaração `<?xml?>` na escrita.
- Não rejeita `<` ou `&` crus dentro de valores de atributo, como o padrão exige.

## Limites

Concatenação de strings: parse e escrita são O(n²). Adequado a documentos pequenos e médios.

Licença: Apache 2.0 (`LICENSE`).
