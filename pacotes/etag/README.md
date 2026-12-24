# etag

Gera ETags e decide quando responder 304 (o cliente já tem) ou 412 (alguém mudou antes de você).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {etag}`.

```ofs
attach {F:../lib/etag.ofs}

core main() {
    forge e: obsidian = etag_de("<h1>Oi</h1>");
    echo("ETag: " + e);
    echo(etag_decide("GET", e, "", e));               // 304: nao precisa mandar de novo
    echo(etag_decide("PUT", e, "\"outra\"", ""));     // 412: alguem mudou antes
}
```

## API

| Função | O que faz |
|---|---|
| `etag_de(conteudo: obsidian) -> obsidian` | ETag forte de um conteudo em texto: muda se qualquer byte mudar. |
| `etag_fraca(versao: obsidian) -> obsidian` | ETag fraco a partir de uma versao ou data que voce ja tem, sem ler o conteudo. Aspas, espacos e caracteres de controle na versao sao erro de programa. |
| `etag_decide(metodo: obsidian, etag: obsidian, if_match: obsidian, if_none_match: obsidian) -> stone` | Status que os cabecalhos condicionais pedem: 304 (o cliente ja tem), 412 (o recurso mudou; nao grave) ou 200 (siga normalmente). `etag` e o do recurso agora, ou "" se ele nao existe. Passe "" para o cabecalho que nao veio. Chame antes de gravar: assim dois usuarios nao apagam a mudanca um do outro. |

## Limites

- Não trata `If-Modified-Since` nem `If-Unmodified-Since`.
- `etag_de` recebe texto, que no OFS não guarda byte 0: para binários, use `etag_fraca` com a versão ou um hash seu.

## Testes

```bash
bash pacotes/etag/tests/run.sh
```

## Dependências

Nenhum outro pacote.
