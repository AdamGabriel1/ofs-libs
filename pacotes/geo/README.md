# geo

Contas com latitude e longitude: distância, rumo, destino, geohash com vizinhos e ponto dentro de polígono.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {geo}`.

```ofs
attach {F:../lib/geo.ofs}

core main() {
    forge sp: GeoPonto = geo_ponto(-23.5505, -46.6333);
    forge rj: GeoPonto = geo_ponto(-22.9068, -43.1729);
    echo((geo_distancia(sp, rj) / 1000.0) as stone);            // 360
    echo(geo_hash(geo_ponto(57.64911, 10.40744), 6));           // u4pruy
    echo(ofs_array_len(geo_hash_vizinhos("u4pruy")));           // 8
}
```

## API

| Função | O que faz |
|---|---|
| `geo_ponto(lat: crystal, lon: crystal) -> GeoPonto` | Ponto a partir de latitude e longitude em graus. |
| `geo_valido(p: GeoPonto) -> bool` | Latitude entre -90 e 90 e longitude entre -180 e 180? (NaN nao passa.) |
| `geo_distancia(a: GeoPonto, b: GeoPonto) -> crystal` | Distancia em metros pela superficie (formula de haversine). |
| `geo_rumo(a: GeoPonto, b: GeoPonto) -> crystal` | Rumo inicial de `a` para `b`, em graus de 0 (norte) a 360, sentido horario. |
| `geo_destino(a: GeoPonto, rumo: crystal, metros: crystal) -> GeoPonto` | Ponto a `metros` de `a` seguindo o rumo inicial em graus. |
| `geo_hash(p: GeoPonto, n: stone) -> obsidian` | Geohash com `n` caracteres (1 a 12). "" se o ponto ou o tamanho for invalido. |
| `geo_hash_caixa(h: obsidian) -> GeoCaixa` | Caixa coberta pelo geohash (maiusculas aceitas). ok=false se for vazio, tiver mais de 12 caracteres ou caractere invalido. |
| `geo_centro(c: GeoCaixa) -> GeoPonto` | Centro da caixa. |
| `geo_hash_vizinhos(h: obsidian) -> Array<obsidian>` | Os geohashes em volta, do mesmo tamanho (8, ou menos perto dos polos). Para buscar por perto, procure no proprio e nestes. Vazio se `h` for invalido. |
| `geo_dentro(p: GeoPonto, poligono: Array<GeoPonto>) -> bool` | O ponto esta dentro do poligono? Os vertices nao precisam repetir o primeiro no fim. Na borda o resultado pode ser qualquer um dos dois. |

Tipos:

```ofs
monolith GeoPonto { lat: crystal  lon: crystal }
monolith GeoCaixa { ok: bool  sul: crystal  oeste: crystal  norte: crystal  leste: crystal }
```

## Limites

- Trata a Terra como esfera: erro de até 0,5% na distância.
- `geo_dentro` usa coordenadas planas: não serve para polígonos que cruzam o meridiano 180 ou contêm um polo.

## Testes

```bash
bash pacotes/geo/tests/run.sh
```

## Dependências

Nenhum outro pacote.
