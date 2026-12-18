# mime-tipos

Identifica tipos MIME a partir de extensões de arquivo, lista as extensões de
um tipo e diz se um tipo é textual ou binário. Valida a estrutura de um tipo
segundo o RFC 6838. Em OFS puro, sem dependências.

A tabela é curada (62 extensões comuns); extensões de duas letras que levam ao
mesmo tipo (`jpg`/`jpeg`, `yaml`/`yml`) aparecem duas vezes.

## Uso

```ofs
attach {F:caminho/para/mime-tipos/lib/mime_tipos.ofs}

forge tipo: obsidian = mime_por_extensao("pdf");     // "application/pdf"
forge exts: Array<obsidian> = mime_extensoes("image/jpeg");   // ["jpg", "jpeg"]

if (mime_e_texto("text/plain; charset=utf-8")) { /* ... */ }
if (mime_e_binario("application/pdf")) { /* ... */ }
if (!mime_validar("texto")) { /* sem barra: invalido */ }
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `mime_por_extensao(ext)` | extensão com ou sem ponto, caixa livre | tipo MIME, ou `""` |
| `mime_extensoes(tipo)` | tipo MIME (caixa livre, ignora parâmetros) | `Array<obsidian>` |
| `mime_e_texto(tipo)` | tipo com ou sem parâmetros | `bool` |
| `mime_e_binario(tipo)` | idem | `bool` |
| `mime_validar(tipo)` | tipo completo, com parâmetros | `bool` |
| `mime_todas_extensoes()` | — | todas as extensões da tabela |

- `mime_e_texto`: `text/*` mais um grupo textual explícito (`application/json`,
  `application/xml`, `application/javascript`, `application/yaml`,
  `application/xhtml+xml`, `image/svg+xml`, `application/toml`).
- `mime_e_binario`: todo tipo válido que não é textual — **incluindo tipos
  válidos desconhecidos** (`application/x-qualquer`), o padrão conservador.
- Tipo com estrutura inválida não é nem texto nem binário.

## Validacao (RFC 6838)

`tipo/subtipo` com uma barra; tipo e subtipo com 1..127 caracteres do conjunto
do RFC (letras, dígitos e `!#$&^_+.-`); comprimento total até 255. Parâmetros
`; nome=valor` com espaços tolerados ao redor de `=`; valor pode ser `token`
ou string entre aspas simples ou dupla (a aspa do fim tem de fechar).
Parâmetro sem `=`, nome vazio ou valor vazio são inválidos.

## Testes

```
bash pacotes/mime-tipos/tests/run.sh
```

79 checagens: mapeamentos (62 extensões), caixa alta/baixa, extensão
desconhecida/vazia/com espaço, `extensoes` reverso, texto/binário com
parâmetros, validação estrutural (com e sem parâmetros, aspas, subtipo
`+xml`/`vnd`/`x-`, comprimentos, caracteres proibidos) e a checagem de que
a tabela inteira devolve tipos válidos.

## O que não faz

- **Não inspeciona conteúdo binário** (magic bytes): só a extensão decide.
- **Não avalia segurança** de tipo (nada de "é seguro abrir?").
- Não é o registro IANA completo: sem sniffing de `Content-Type` de HTTP,
  sem negociação de conteúdo (isso é papel de outros pacotes).
- Sem parâmetros em `mime_extensoes` (a tabela não guarda parâmetros).
- Tipos com charset só são separados nos testes de texto/binário; a tabela de
  extensões não conhece parâmetros.

## Dependências

Nenhuma.

Referência: RFC 6838 (Media Type Specifications).
