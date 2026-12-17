# ADR 0001: escopo e tratamento de erro do jsonl

## Status

Aceito.

## Contexto

O pedido é "lê e escreve JSON Lines, com erro informando o número da linha". O
repositório já tem o pacote `json` (ofs-libs), cuja API devolve -1 e
`jsonx.last_error()` com a posição em bytes. Faltava traduzir "posição em bytes"
para "linha N".

## Decisão

- O pacote não lê arquivos: recebe texto. Isso evita o risco de "ler arquivos
  inteiros sem limite" apontado no escopo — o limite é responsabilidade de quem
  abre o arquivo.
- Erro em qualquer linha: `ok=false`, `erro = "linha N: <motivo>"` e
  **lista de valores vazia**. Nada de resultado parcial silencioso.
- Linha em branco é erro (a especificação do JSON Lines não permite); CR no fim
  é tolerado porque o editor Windows mais descuidado gera CRLF.
- A dependência `json` é anexada por caminho relativo
  (`attach {F:../../json/lib/json.ofs}`) porque `attach {json}` acha a stdlib
  `json.ofs` primeiro (ordem de busca documentada na linguagem). É o padrão já
  usado por `json-resposta`, `senha` e `zip`.
- `jsonl_escrever` devolve "" se algum handle for inválido, em vez de pular o
  registro: pular geraria um arquivo silenciosamente menor que a entrada.

## Consequências

- Quem quer streaming linha a linha usa `jsonl_parsear_linha` em seu próprio laço.
- CRLF é aceito na entrada, mas a saída é sempre LF.
