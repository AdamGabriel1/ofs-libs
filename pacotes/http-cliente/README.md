# http-cliente

Cliente HTTP/1.1 em OFS para `http://` (sem TLS). Hoje so faz GET e POST.

## Uso

```ofs
attach {F:lib/http_cliente.ofs}

forge cabs: Array<obsidian> = [];
ofs_array_push(cabs, "Accept: text/plain");
forge r: HttpResposta = http.obter("http://exemplo.test/caminho", cabs, 5000, 5);
if (r.ok) {
    echo(ofs_stone_to_obsidian(r.status) + " " + r.corpo);
} else {
    echo("erro: " + r.erro);
}
```

`http.enviar(url, corpo, cabs, ms, max_redir)` faz POST com `Content-Length` automatico.

## Funcoes

| Funcao | Descricao |
|---|---|
| `http.obter(url, cabs, ms, max_redir)` | GET |
| `http.enviar(url, corpo, cabs, ms, max_redir)` | POST |
| `http.url(texto)` | Interpreta `http://host[:porta][/caminho]` (`HttpUrl`) |

`HttpResposta`: `ok`, `status`, `cabecalhos` (linhas `Nome: valor`), `corpo`, `erro`.

`ok` indica que a resposta HTTP foi lida e interpretada, nao que o status seja de sucesso.
Uma resposta 4xx ou 5xx vem com `ok = true` e `status` com o codigo; cheque `status` tambem.
`ok = false` so com erro de transporte ou de protocolo, e entao `erro` traz o motivo.

Erros em `erro`: `url_invalida`, `conexao`, `envio`, `leitura_ou_prazo`, `prazo_invalido`, `resposta_invalida`,
`chunked_invalido`, `transferencia_nao_suportada`, `redirecionamento_excedido`, `redirecionamento_invalido`,
`cabecalho_invalido`, `timeout_invalido`, `resposta_grande`.

## Limites

- Linux only. O prazo usa as constantes de socket do Linux (`SOL_SOCKET`, `SO_RCVTIMEO`, `SO_SNDTIMEO`) e
  `MSG_NOSIGNAL` do Linux; em outros sistemas os valores estao errados.
- So `http://`. HTTPS nao e suportado (ver `docs/adr/0001-escopo.md`).
- `Transfer-Encoding: chunked` e decodificado (trailers ignorados); outra codificacao de transferencia gera erro.
- O corpo e texto: bytes NUL cortam o corpo.
- Se chegar menos do que o `Content-Length` anuncia, o resultado e `resposta_truncada`. Sem `Content-Length` nem `chunked`, o fim da conexao encerra o corpo e um corte nao e percebido.
- O prazo vale por operacao de envio e de recebimento, nao como prazo total. O connect usa 15 s fixos do `net`.
- Redirecionamento so segue `Location` absoluto (`http://`) ou de caminho (`/...`).
- Ao redirecionar para outro host ou porta, `Authorization`, `Cookie` e `Proxy-Authorization` sao descartados.
  No mesmo host e porta eles continuam.
- `Content-Length` nao pode vir em `cabs`: o cliente calcula o seu no POST, e o do chamador gera `cabecalho_invalido`.
- Host com `?`, `#`, `[` (IPv6) ou `@` e recusado por `http.url`.

## Testes

```
bash pacotes/http-cliente/tests/run.sh
```

Os testes sobem `tests/servidor_falso.ofs` em 127.0.0.1 numa porta livre. Nao usam internet.
