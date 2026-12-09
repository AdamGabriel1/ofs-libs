# ODL: linguagem de documentos do OFS

ODL (Obsidian Document Language) é a linguagem estrutural de documentos do ecossistema OFS. Você escreve o código em arquivos `.odl`, e a ferramenta `odlc.ofs` (da distribuição do ofs) gera um documento HTML5. O código-fonte continua sendo ODL. O HTML é o formato de distribuição web.

Este documento descreve só a parte que o pacote `oes-odl` usa. A referência completa está no repositório do ofs, em `docs/ODL_REFERENCE.md` (e `docs/en/ODL_REFERENCE.md`).

## Extensão

`.odl`

## Sintaxe mínima

```odl
page "Documentação" "pt"
skin "tema.css"

flow
  deck.topbar
    title1 "Documentação"
    link.botao "Começar" "#inicio"
  stage#conteudo
    band.inicio
      title2 "Início"
      text "Bem-vindo ao projeto."
```

Este é o arquivo `exemplos/documento.odl` do pacote. Ao compilá-lo, a saída contém trechos como:

```html
<!doctype html><html lang="pt">
<title>Documentação</title>
<link rel="stylesheet" href="tema.css">
<nav class="topbar"><h1>Documentação</h1>
<a class="botao" href="#inicio">Começar</a>
```

Esses trechos são os que os testes do pacote (`tests/test_oes_odl.ofs`) conferem no HTML gerado.

Regras de sintaxe usadas aqui:

- A indentação delimita abertura e fechamento de elementos.
- O nome de um elemento pode levar classe (`.classe`) e id (`#id`), por exemplo `stage#conteudo` e `link.botao`.
- Texto entre aspas é escapado por padrão.

## Principais diretivas

| Diretiva | Tag HTML | Finalidade |
|---|---|---|
| `page "título" "idioma"` | `<title>` e `<html lang>` | Título e idioma do documento |
| `skin "arquivo.css"` | `<link rel="stylesheet">` | Folha de estilos |
| `flow` | `<body>` | Corpo do documento |
| `deck` | `<nav>` | Barra de navegação |
| `stage` | `<main>` | Conteúdo principal |
| `band` | `<section>` | Seção de conteúdo |
| `tile` | `<article>` | Bloco independente (cartão, artigo) |
| `title1`, `title2`, `title3` | `<h1>`, `<h2>`, `<h3>` | Títulos |
| `text "texto"` | `<p>` | Parágrafo |
| `link "rótulo" "url"` | `<a href="url">` | Link ou âncora |
| `asset "caminho" "alt"` | `<img src="caminho">` | Imagem |
| `mark "texto"` | `<div>` | Conteúdo em Markdown, convertido para HTML |
| `raw "código"` | nenhum | HTML bruto, sem escape |
| `wire "script.js"` | `<script src="...">` | Script clássico |
| `spark "modulo.js"` | `<script type="module">` | Módulo JavaScript ES |
| `pulse "código"` | `<script>` | JavaScript inline |
| `server "código"` | bloco de modelo de servidor | Código de template do lado do servidor |

Também são aceitas formas com chaves `{}` e `end`, e assinaturas tipadas em `component`. Elas estão na referência do ofs.

## Como compilar com o pacote oes-odl

O pacote chama `odlc.ofs` por você.

```ofs
attach {F:lib/oes_odl.ofs}

core main() {
    forge r: OdlResultado = oes_odl.compila("exemplos/documento.odl", "saida/index.html");
    if (!r.ok) { echo(r.erro); }
}
```

- `oes_odl.compila(entrada, saida)` devolve `OdlResultado`, com `ok` (bool) e `erro` (texto, vazio quando `ok` é verdadeiro).
- A extensão de `entrada` deve ser `.odl`. Outra extensão retorna erro.
- A pasta de `saida` precisa existir. Se não existir, o resultado é `ok = false`.
- A saída anterior é apagada antes da compilação, para que uma falha não pareça sucesso.
- A ferramenta é procurada em `/usr/share/ofs/tools`, ou na pasta indicada pela variável `OES_ODL_FERRAMENTAS`.
- É preciso ter o binário `ofs` no `PATH`.

Para compilar direto com o ofs, sem o pacote:

```bash
ODLC_INPUT=documento.odl ODLC_OUTPUT=public/index.html ofs run ofs/tools/odlc.ofs
```

## Limitações conhecidas

- O compilador não detecta erro de sintaxe no `.odl`. Ele sai com código 0 mesmo com entrada inválida.
- Por isso, `compila` só reporta falha quando a ferramenta sai com código diferente de zero ou quando nenhuma saída é gravada (arquivo ausente ou vazio). Um `.odl` com erro que ainda gera HTML parcial retorna `ok = true`.
- `compila` não valida o HTML gerado. Ele confere só a existência e o tamanho do arquivo de saída.
- `raw` e `server` emitem conteúdo sem escape. Não use com texto que não seja confiável.
- Os testes do pacote exigem o binário `ofs` e as ferramentas `oesc.ofs` e `odlc.ofs` instaladas.

## Testes

```bash
bash pacotes/oes-odl/tests/run.sh
```

Veja também [OES.md](OES.md) para a linguagem de estilos usada pelo `skin`.
