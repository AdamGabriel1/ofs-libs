# ADR 0001: escopo do msgpack 0.1.0

Status: aceito (beta).

## Contexto

Precisamos de serialização binária compacta para uso com redis e websocket. OFS ainda não tem genéricos nem tipos soma, então não dá para expor um valor heterogêneo como um único tipo de retorno.

## Decisões

- **Buffer = `Array<stone>` de bytes (0..255).** Reusa `ofs_array_*`, sem tipo novo. Quem envia pelo socket converte no ponto de uso.
- **Arrays e maps em streaming.** `pack_array`/`pack_map` escrevem só o cabeçalho; os itens seguem. Na leitura, `leia` devolve o cabeçalho e o chamador lê os `n` (ou `2n`) itens. Isso evita árvore de valores, que OFS não modela sem genéricos.
- **Erro por campo, sem exceção.** `Item.ok` e `Leitor.erro`/`motivo`. Nenhuma função aborta o programa com entrada inválida.
- **Formato mais curto na escrita**, como manda a especificação (fixint, uint8..64, int8..64, str8..32, bin8..32, array16/32, map16/32).
- **Monolith fora do namespace**, como `HeapTopo` em `heap.ofs`.
- **Float64 por bits**: a escrita e a leitura reinterpretam o `crystal` por ponteiro (`fracture`), sem conversão numérica.

## Fora do escopo (0.1.0)

- float32 (0xca): exige conversão de precisão; sai como erro.
- Extensões e timestamps: não há tipo de extensão em OFS ainda.
- uint64 acima de 2^63-1: não cabe em `stone`; sai como erro em vez de valor incorreto.
- str com byte 0x00: `obsidian` é terminado em NUL; sai como erro.
- Mapeamento automático de tipos (`pack(valor)` genérico): depende de genéricos.
- Desempenho medido: não medido nesta versão.

## Consequências

Uso direto é possível com um laço simples. Quem quer um valor aninhado monta a estrutura no próprio código até existir uma forma melhor de modelar.
