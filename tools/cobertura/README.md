# cobertura

Cobertura de linhas para programas OFS: mostra, por arquivo, quantas linhas executáveis foram tocadas, com a lista das não tocadas.

- Código: `lib/cobertura.py` (Python 3, sem dependências).
- Testes: `python3 -m unittest discover -s tests -v` (requer `ofs` no PATH).

## Uso

    python3 tools/cobertura/lib/cobertura.py <programa.ofs>
    python3 tools/cobertura/lib/cobertura.py <pasta_de_testes>  [--raiz DIR] [--ofs BIN]

- Pasta: roda cada `*.ofs` da pasta e soma as linhas tocadas.
- Medidos: todos os `.ofs` do pacote (pai de `tests/`, ou `--raiz`), exceto pastas `tests`.
- Os arquivos do usuário não são alterados: a instrumentação ocorre numa cópia em diretório temporário, removida ao final.

Exemplo de saída:

    lib/calc.ofs: 2/3 linhas (66.7%) | nao tocadas: 5
    TOTAL: 2/3 linhas (66.7%)

## Como funciona

`ofs` 3.0.11 não expõe hook de execução por linha (`run`, `ir`, `ast`, `fossil` não dão rastro). Por isso a ferramenta copia o pacote, insere `cob_hit("arquivo:linha");` antes de cada linha executável dos módulos medidos e lê os marcadores que o programa imprime.

## Limites

shortcut: o ofs não expõe hook de execução por linha; instrumentação por cópia temporária. Limites: linha com varios comandos conta como uma; `if (...)` sem chaves seguido de corpo na linha seguinte não é medido; blocos `monolith` são ignorados pela palavra-chave; arquivos fora do pacote não são medidos; a saída do próprio programa não pode conter o prefixo `@@COB `. Subir para rastreio nativo do runtime quando o ofs expuser um hook de execução por linha.
