# ADR 0001: representação de entrada e saída do hkdf

## Status

Aceito.

## Contexto

HKDF (RFC 5869) trabalha com octet strings; material de chave tem byte 0 com
frequência (o caso 3 do Apendice A tem salt vazio, e chaves derivadas cruzam
zero em ~1/256 dos bytes). O `obsidian` da OFS termina em NUL e não guarda
byte 0 — não dá para devolver uma chave como texto cru.

## Decisão

- Entradas binárias (salt, IKM, info) entram como buffer `*stone` +
  comprimento, o padrão do `hmac`: aceita byte 0 e é o que o RFC pede.
- Saídas (PRK, OKM) em hex minúsculo, o padrão do `hmac` e do `sha512` para
  digestos. PRK volta ao `expand` como os mesmos 64 dígitos hex — sem
  ambiguidade.
- Erro de parâmetro é `quake` com mensagem, não valor sentinela: follow-up do
  estilo do `hmac` (chamadas com tamanho negativo já param lá).
- Limite superior de `tamanho` = 8160 (255 × 32), do RFC; abaixo disso a
  política de tamanho é do chamador.

## Consequências

- Quem quer bytes crus converte o hex (o `hex` do repositório decodifica).
- Sem streaming: cada chamada aloca os buffers da iteração atual.
