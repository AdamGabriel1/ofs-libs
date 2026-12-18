# ADR 0001: referência para os testes e o modo teste na escolha de máscara

## Status

Aceito.

## Contexto

O pedido pedia geração de QR Code (ISO/IEC 18004) com "vetores conhecidos de
máscara e correção de erro". Para um gerador, o vetor que vale é a **matriz
completa**: uma matriz que bate byte a byte só existe se a escolha de versão,
o bitstream, o Reed-Solomon, a intercalação, a montagem, a informação de
formato e a máscara escolhida estiverem todos certos.

## Decisão

- Referência dos testes: a biblioteca `qrcode` do Python (BSD), versão 8.2 —
  16 casos (4 entradas × 4 níveis), matrizes transcritas literalmente para
  `test_qrcode.ofs`. Uso de **dados gerados** por ela, sem copiar código; a
  licença permissiva está registrada aqui e o mesmo método (referência de
  terceiros para vetores oficiais) já foi usado no `hkdf` (RFC 5869) e no
  `ed25519` (RFC 8032).
- Vetores extras que não dependem da referência: GF(256) com o exemplo
  clássico `0x53 × 0xCA = 0x8F` (polinômio 0x11D) e os erros de entrada.
- A escolha de máscara compara os 8 padrões **com a informação de formato em
  modo teste (células em branco, módulo escuro apagado)**, e a matriz final só
  recebe o formato real depois da máscara vencedora — é o que o ISO
  especifica e o que a referência faz (`setup_type_info(test=True)`).
- N4 calculado da fração exata `|escuros·100 − 50·n²| / (5·n²)`: truncar a
  percentagem antes do módulo deslocaria a nota quando a percentagem real cruza
  um inteiro (ex.: 45,58% → desvio real 4,42 é nota 0; 45 inteiro → desvio 5 é
  nota 10).
- Desempate da máscara: primeiro mínimo (comparação estrita), como a
  referência.

## Consequências

- Bater com a referência valida o pipeline inteiro, mas não é certificação de
  leitura por scanners: `qpdf`-equivalente não existe para QR; a validade vem
  de o resultado ser idêntico ao de um gerador amplamente usado.
- Se a biblioteca de referência mudar a escolha de máscara numa versão
  futura, os testes apontam exatamente onde olhar (a penalidade e o modo
  teste estão documentados aqui).
