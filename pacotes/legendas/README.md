# legendas

Lê e escreve legendas SRT e WebVTT, converte de um formato para o outro e corrige a sincronia.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {legendas}`.

```ofs
attach {F:../lib/legendas.ofs}

core main() {
    forge r: LegRes = leg_le_srt("1\n00:00:01,000 --> 00:00:02,500\nOla\n");
    if (!r.ok) { echo(r.erro); return; }
    // meio segundo mais tarde, em WebVTT
    echo(leg_escreve_vtt(leg_desloca(r.itens, 500)));    // ... 00:00:01.500 --> 00:00:03.000 ...
}
```

## API

| Função | O que faz |
|---|---|
| `leg_nova(inicio: stone, fim: stone, texto: obsidian) -> Legenda` | Uma legenda de `inicio` a `fim`, em ms. |
| `leg_tempo(s: obsidian) -> stone` | "HH:MM:SS,mmm", "HH:MM:SS.mmm" ou "MM:SS.mmm" para milissegundos; -1 se invalido. |
| `leg_tempo_texto(ms: stone, sep: obsidian) -> obsidian` | Milissegundos para "HH:MM:SS" + separador + "mmm". Negativo vira zero. |
| `leg_le_srt(s: obsidian) -> LegRes` | Le SRT. Em erro, `erro` diz a linha. |
| `leg_le_vtt(s: obsidian) -> LegRes` | Le WebVTT. Blocos NOTE, STYLE e REGION sao ignorados. |
| `leg_escreve_srt(itens: Array<Legenda>) -> obsidian` | Escreve SRT, numerando de 1 em diante. |
| `leg_escreve_vtt(itens: Array<Legenda>) -> obsidian` | Escreve WebVTT, com os ids e ajustes de posicao que houver. |
| `leg_desloca(itens: Array<Legenda>, ms: stone) -> Array<Legenda>` | Adianta (ms negativo) ou atrasa todas. O que terminaria antes de zero sai; o que comecaria antes de zero comeca em zero. |

Tipos:

```ofs
monolith Legenda { inicio: stone  fim: stone  texto: obsidian  id: obsidian  ajustes: obsidian }
monolith LegRes { ok: bool  erro: obsidian  itens: Array<Legenda> }
```

## Limites

- O texto precisa estar em UTF-8; SRT antigo em Latin-1 deve ser convertido antes.
- Marcas dentro do texto (`<i>`, `<c>`) passam como estão.
- Blocos `NOTE`, `STYLE` e `REGION` do WebVTT são descartados.

## Testes

```bash
bash pacotes/legendas/tests/run.sh
```

## Dependências

Nenhum outro pacote.
