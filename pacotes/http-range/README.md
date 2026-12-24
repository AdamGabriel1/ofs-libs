# http-range

Interpreta o cabeçalho `Range` e diz quais bytes mandar, para retomar downloads e avançar vídeos.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {http_range}`.

```ofs
attach {F:../lib/http_range.ofs}

core main() {
    forge corpo: obsidian = "conteudo do arquivo";
    forge n: stone = ofs_str_len(corpo);
    forge r: RangeRes = range_le("bytes=0-7", n);
    echo(r.status);                                                      // 206
    cycle (h in range_cabecalhos(r, n)) { echo(h); }
    forge f: Faixa = r.faixas[0];
    echo(ofs_str_substr(corpo, f.ini, range_bytes(f)));                  // conteudo
}
```

## API

| Função | O que faz |
|---|---|
| `range_le(cabecalho: obsidian, tamanho: stone, max: stone = 8) -> RangeRes` | Le o cabecalho Range ("" se nao veio) para um conteudo de `tamanho` bytes. Cabecalho que nao da para entender vale como ausente, como manda a RFC. Mais de `max` faixas ou faixas sobrepostas tambem dao 200: seriam um jeito barato de fazer o servidor trabalhar demais. |
| `range_conteudo(f: Faixa, tamanho: stone) -> obsidian` | Valor do cabecalho Content-Range de uma faixa: "bytes 0-99/1000". |
| `range_bytes(f: Faixa) -> stone` | Quantos bytes tem a faixa (o Content-Length). |
| `range_cabecalhos(r: RangeRes, tamanho: stone) -> Array<obsidian>` | Cabecalhos da resposta, no formato "Nome: valor", para 200, 416 ou 206 de uma faixa. Com varias faixas o corpo precisa ser multipart/byteranges: quem nao quiser montar isso pode responder 200. |
| `range_se(if_range: obsidian, etag: obsidian, modificado: obsidian) -> bool` | O Range deve ser obedecido, dado o cabecalho If-Range? Vale se ele nao veio ou se for igual ao ETag forte ou ao Last-Modified atuais. Se der false, mande tudo com 200: o arquivo mudou. |

Tipos:

```ofs
monolith Faixa { ini: stone  fim: stone }
monolith RangeRes { status: stone  faixas: Array<Faixa> }
```

## Limites

- Não lê o arquivo nem monta o corpo.
- Várias faixas em uma resposta pedem `multipart/byteranges`, que o pacote não monta: responda 200 nesse caso.

## Testes

```bash
bash pacotes/http-range/tests/run.sh
```

## Dependências

Nenhum outro pacote.
