# jsonl

Leitura e escrita de JSON Lines (jsonlines.org): cada linha é um valor JSON
completo. O erro de leitura aponta o número da linha.

Depende de `json` (ofs-libs), que por cima da stdlib `json.ofs` devolve erros com
posição — aqui a posição vira "linha N: <erro>".

## Uso

```ofs
attach {F:caminho/para/jsonl/lib/jsonl.ofs}

forge r: JsonlResultado = jsonl_ler("{\"a\":1}\n{\"a\":2}\n");
if (!r.ok) { echo(r.erro); }               // "linha 2: ..."
forge t: obsidian = jsonl_escrever(r.valores);  // "{\"a\":1}\n{\"a\":2}\n"

forge l: JsonlLinha = jsonl_parsear_linha("{\"a\": 1}");
forge linha: obsidian = jsonl_serializar_linha(l.valor);
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `jsonl_parsear_linha(linha)` | uma linha | `JsonlLinha { ok, erro, valor }` |
| `jsonl_serializar_linha(valor)` | handle JSON | linha compacta, `""` se handle inválido |
| `jsonl_ler(texto)` | texto JSONL inteiro | `JsonlResultado { ok, erro, valores }` |
| `jsonl_escrever(registros)` | `Array<stone>` de handles | texto com LF no fim, `""` se algum handle inválido |
| `jsonl_validar(texto)` | texto JSONL inteiro | `JsonlValida { ok, erro, total }` |

## Regras de linha

- Separador LF; CR no fim da linha é tolerado (CRLF).
- Linha em branco (vazia ou só espaços) é erro — a especificação não permite.
- Lixo depois do valor na mesma linha é erro.
- Texto vazio é válido: 0 registros.
- Erro em qualquer linha devolve `ok=false` com a lista de valores **vazia**
  (sem resultado parcial) e a mensagem "linha N: <erro>".

## Testes

```
bash pacotes/jsonl/tests/run.sh
```

41 checagens: parse e serialização por linha (objeto, array, número, string,
boolean, null, UTF-8), leitura multi-linha, CRLF, erro apontando a linha certa
(1, 2, última), linha em branco, escrever juntando com LF, ida e volta completa
(ler → escrever → ler) e validação.

## O que não faz

- Não é banco de dados nem append-only log com índice.
- Não lê nem escreve arquivos, nem "arquivos inteiros sem limite": trabalha sobre
  texto entregue pelo chamador (use `fs.read` com juizse de tamanho antes).
- Não faz streaming/lazy: o texto inteiro é dividido e parseado na chamada.
- Não aceita linhas com mais de um valor JSON (`{"a":1} {"b":2}` em uma linha só é erro).
- Não comenta, não aceita JSON5, e mantém as limitações da stdlib `json.ofs`
  (strings sem byte 0, chaves duplicadas mantidas, `\u0000` descartado).

## Dependências

- `json` (ofs-libs) ^0.1.0 — parse com posição no erro e leitura de campo tipada.
  Anexada por caminho relativo (`attach {F:../../json/lib/json.ofs}`), o padrão do
  repositório para não colidir com a stdlib `json`.

Decisões de escopo: `docs/adr/0001-escopo-e-erros.md`.
