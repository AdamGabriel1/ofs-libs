# gpx

Lê e escreve trilhas GPX e calcula distância, subida acumulada e duração.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {gpx}`.

```ofs
attach {F:../lib/gpx.ofs}

core main() {
    forge g: Gpx = gpx_novo("Corrida");
    ofs_array_push(g.pontos, gpx_ponto(-23.5874, -46.6576, 1700000000));
    ofs_array_push(g.pontos, gpx_ponto(-23.5884, -46.6586, 1700000060));
    forge texto: obsidian = gpx_escreve(g);

    forge lida: Gpx = gpx_le(texto);
    echo(lida.nome, ": ", gpx_distancia(lida) as stone, " m em ", gpx_duracao(lida), " s");    // Corrida: 150 m em 60 s
}
```

## API

| Função | O que faz |
|---|---|
| `gpx_novo(nome: obsidian) -> Gpx` | Trilha vazia. |
| `gpx_ponto(lat: crystal, lon: crystal, tempo: stone = -1, segmento: stone = 0) -> GpxPonto` | Ponto de trilha. Ponha com ofs_array_push em g.pontos e, se tiver, preencha altitude e tem_altitude. |
| `gpx_le(texto: obsidian) -> Gpx` | Le o texto de um arquivo GPX 1.0 ou 1.1: pontos das trilhas (trk), das rotas (rte) e marcos (wpt). |
| `gpx_escreve(g: Gpx) -> obsidian` | O texto do arquivo GPX 1.1. |
| `gpx_distancia(g: Gpx) -> crystal` | Distancia percorrida em metros, na horizontal. Nao soma o salto entre um segmento e outro. |
| `gpx_subida(g: Gpx, ruido: crystal = 3.0) -> crystal` | Subida acumulada em metros. So conta quando passa de `ruido` metros, porque a altitude do GPS treme. |
| `gpx_duracao(g: Gpx) -> stone` | Segundos entre o primeiro e o ultimo ponto com horario. 0 se nao houver. |

Tipos:

```ofs
monolith GpxPonto { lat: crystal  lon: crystal  tem_altitude: bool  altitude: crystal  tempo: stone  segmento: stone }
monolith GpxMarco { nome: obsidian  lat: crystal  lon: crystal }
monolith Gpx { ok: bool  erro: obsidian  nome: obsidian  pontos: Array<GpxPonto>  marcos: Array<GpxMarco> }
```

## Limites

- Usa o pacote `xml`, feito para documentos pequenos: 4.000 pontos levaram cerca de 12 s para ler no build nativo. Não aceita CDATA.
- Extensões (batimentos, cadência) são ignoradas.
- A distância não considera a inclinação.

## Testes

```bash
bash pacotes/gpx/tests/run.sh
```

## Dependências

- `geo`
- `xml`
