# Changelog

## 0.1.1

- Corrige a compilação com `ofs build`, que falhava; no interpretador nada muda. O compilador perde o
  tipo de `ofs_array_get(m, i)` usado como argumento de outra função `ofs_array_*`; a biblioteca passa a usar `m[i]`.

## 0.1.0

- Primeira versão: `qr_gerar` (modo byte, UTF-8, níveis L/M/Q/H, versões 1–10,
  escolha de versão e máscara pela penalidade do ISO), `qr_validar`,
  `qr_para_ascii` e `qr_para_svg`.
- Correções no caminho até bater com a referência: pares de colunas do
  zigue-zague derivam da coluna crua (o ajuste da coluna 6 vale só para a
  coluna da vez), comparação de máscaras com a informação de formato em modo
  teste (em branco) como manda o ISO, e a nota N4 calculada da fração exata
  em vez de truncar a percentagem antes do módulo.
- Testes em `tests/test_qrcode.ofs` (67 checagens): matrizes completas contra
  a referência da biblioteca `qrcode` do Python (BSD — dados, não código) nos
  quatro níveis e quatro entradas.
