# geojson

Lê e escreve GeoJSON e responde se um ponto está dentro de uma área.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {geojson}`.

```ofs
attach {F:../lib/geojson.ofs}

core main() {
    forge props: stone = json.obj();
    json.put(props, "nome", json.str("Marco zero"));
    forge ponto: stone = geojson_ponto(geo_ponto(-23.5505, -46.6333));
    forge texto: obsidian = geojson_escreve([geojson_feature(ponto, props)]);
    echo(texto);

    forge g: GeoJson = geojson_le(texto);
    echo(geojson_prop(g.itens[0], "nome"), " ", g.itens[0].pontos[0].lat);    // Marco zero -23.5505
}
```

## API

| Função | O que faz |
|---|---|
| `geojson_ponto(p: GeoPonto) -> stone` | Geometria de um ponto (no do modulo json). |
| `geojson_linha(ps: Array<GeoPonto>) -> stone` | Geometria de uma linha com 2 pontos ou mais. |
| `geojson_area(ps: Array<GeoPonto>) -> stone` | Geometria de uma area sem buracos, dada pelo contorno. Fecha o anel e poe no sentido anti-horario, como manda a RFC. |
| `geojson_feature(geometria: stone, props: stone = -1, id: obsidian = "") -> stone` | Feature: uma geometria com propriedades. `props` e um objeto do modulo json, ou -1. |
| `geojson_escreve(features: Array<stone>) -> obsidian` | Texto GeoJSON de uma colecao de features. |
| `geojson_le(texto: obsidian) -> GeoJson` | Le um texto GeoJSON: colecao, feature ou geometria solta. MultiPoint, MultiLineString, MultiPolygon e GeometryCollection viram varios itens com as mesmas propriedades. |
| `geojson_parte(i: GeoItem, k: stone) -> Array<GeoPonto>` | Pontos da parte `k`: a linha, o contorno (0) ou um buraco (1 em diante). |
| `geojson_dentro(i: GeoItem, p: GeoPonto) -> bool` | O ponto esta dentro da area? Descontados os buracos. false para pontos e linhas. |
| `geojson_prop(i: GeoItem, nome: obsidian, padrao: obsidian = "") -> obsidian` | Uma propriedade como texto; numero e booleano sao convertidos. `padrao` se nao houver. |

Tipos:

```ofs
monolith GeoItem { tipo: obsidian  id: obsidian  pontos: Array<GeoPonto>  partes: Array<stone>  props: stone }
monolith GeoJson { ok: bool  erro: obsidian  itens: Array<GeoItem> }
```

## Limites

- Descarta a altitude (terceiro número da coordenada).
- `geojson_area` escreve áreas sem buracos; na leitura os buracos funcionam.
- Áreas que cruzam o meridiano 180 não são tratadas.
- Usa os nós do módulo `json`: `json.reset()` invalida as propriedades lidas.

## Testes

```bash
bash pacotes/geojson/tests/run.sh
```

## Dependências

- `geo`
