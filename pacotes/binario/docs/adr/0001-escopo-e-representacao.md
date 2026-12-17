# ADR 0001: escopo e representação de bytes do pacote binario

## Status

Aceito.

## Contexto

Vários pacotes precisam ler e escrever inteiros em buffers binários (pdf, checksums,
protocolos). O `hex` e o `codificacao` já têm helpers de byte (`hex_get8`, `cod_get32be`),
mas cada pacote os copia, e nenhum tem verificação de limites com capacidade explícita.
Antes de escrever este pacote, confirmamos no código-fonte da linguagem (docs/LANGUAGE_REFERENCE.md
seção 2 e ofs/stdlib/runtime/facet.ofs) como a OFS representa bytes e inteiros.

## Decisão

- Operar sobre memória crua (`*stone` + capacidade em bytes), não sobre `Array<stone>`:
  é o padrão de `hex`, `codificacao` e do trabalho com formatos binários, e evita cópias.
- Toda função recebe a capacidade `cap` e o offset `off`; fora dos limites, leitura
  devolve `-1` (ou `ok=false`) e escrita devolve `false` **sem escrever nada**.
  Escrita parcial nunca acontece — nem quando o erro é descoberto no meio.
- Endianness explícita por sufixo `_be`/`_le`, sem parâmetro booleano: a OFS não tem
  sobrecarga, e sufixos deixam a intenção visível na chamada.
- u32 sem perda: ler mascara com `0xFFFFFFFF`; escrever recusa acima de 4294967295.
  stone tem sinal em 64 bits, então todo u32/u16/u8 cabe sem ambiguidade.
- Valores fora da faixa do tipo (negativo ou acima do máximo sem sinal) são recusados
  na escrita, em vez de truncados silenciosamente.
- Escopo mínimo: u8, u16, u32 e blocos de bytes. u64/i64/float ficam de fora porque
  nenhum pacote inicial precisa deles.

## Consequências

- `pdf` e futuros pacotes binários têm uma base única com limites verificados.
- Quem quiser truncar valores de propósito precisa mascarar antes de chamar.
- A capacidade é informada pelo chamador: um `cap` maior que a memória real continua
  sendo um erro do chamador, como qualquer acesso crua na OFS.
