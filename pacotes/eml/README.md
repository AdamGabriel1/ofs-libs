# eml

Monta e lê mensagens de e-mail com HTML, anexos e acentos. Não envia: para isso, use o `smtp-cliente`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {eml}`.

```ofs
attach {F:../lib/eml.ofs}

core main() {
    forge m: obsidian = eml_monta(eml_endereco("Loja", "loja@exemplo.com"), "ana@exemplo.com", "Seu pedido chegou à loja", "Olá, Ana!", "<p>Olá, <b>Ana</b>!</p>", [eml_anexo("nota.txt", "text/plain", eml_bytes("Total: R$ 10"))], []);
    // envio: smtp_enviar(conexao, "loja@exemplo.com", ["ana@exemplo.com"], m)
    forge e: Eml = eml_le(m);
    echo(eml_cabecalho(e, "Subject"));    // Seu pedido chegou à loja
    echo(eml_texto(e));                   // Olá, Ana!
    echo(e.partes[2].nome);               // nota.txt
}
```

## API

| Função | O que faz |
|---|---|
| `eml_bytes(s: obsidian) -> Array<stone>` | Bytes de um texto. |
| `eml_endereco(nome: obsidian, email: obsidian) -> obsidian` | Endereco com nome: eml_endereco("José", "jose@exemplo.com"). Junte varios com ", ". |
| `eml_anexo(nome: obsidian, tipo: obsidian, conteudo: Array<stone>) -> EmlParte` | Anexo com os bytes do arquivo. `tipo` e o MIME, como "application/pdf". |
| `eml_monta(de: obsidian, para: obsidian, assunto: obsidian, texto: obsidian, html: obsidian, anexos: Array<EmlParte>, extras: Array<obsidian>, quando: stone = -1) -> obsidian` | Mensagem pronta para envio. `de` e `para` vem de eml_endereco. `html` pode ser "", e `anexos` e `extras` podem ser []. `extras` sao cabecalhos a mais, como "Reply-To: a@b.com". `quando` em segundos; -1 usa agora. Copia oculta nao entra aqui: passe o endereco so ao servidor SMTP. |
| `eml_decodifica(s: obsidian) -> obsidian` | Decodifica os trechos =?charset?B?...?= e =?charset?Q?...?= de um cabecalho. |
| `eml_le(mensagem: obsidian) -> Eml` | Le uma mensagem inteira. O conteudo vem de estranhos: nao use o nome do anexo como caminho sem limpar e nao mostre o HTML sem sanitizar. |
| `eml_cabecalho(e: Eml, nome: obsidian) -> obsidian` | Primeiro cabecalho com esse nome, sem diferenciar maiusculas; "" se nao houver. |
| `eml_texto(e: Eml, tipo: obsidian = "text/plain") -> obsidian` | Primeiro texto do `tipo` que nao seja anexo; "" se nao houver. Use "text/html" para o HTML. |

Tipos:

```ofs
monolith EmlParte { tipo: obsidian  nome: obsidian  cid: obsidian  anexo: bool  texto: obsidian  conteudo: Array<stone> }
monolith Eml { ok: bool  erro: obsidian  nomes: Array<obsidian>  valores: Array<obsidian>  partes: Array<EmlParte> }
```

## Limites

- Lê textos em UTF-8, ISO-8859-1, ISO-8859-15 e Windows-1252. Outros charsets são tratados como UTF-8.
- Sem assinatura ou cifra (DKIM, S/MIME, PGP).
- A mensagem inteira fica na memória, e cada byte de anexo ocupa 8.
- Nomes de arquivo divididos em pedaços (`filename*0=`) não são reunidos.

## Testes

```bash
bash pacotes/eml/tests/run.sh
```

## Dependências

- `codificacao`
