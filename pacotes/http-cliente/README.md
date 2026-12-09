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

Erros em `erro`: `url_invalida`, `conexao`, `envio`, `leitura_ou_prazo`, `resposta_invalida`,
`chunked_nao_suportado`, `redirecionamento_excedido`, `redirecionamento_invalido`,
`cabecalho_invalido`, `timeout_invalido`, `resposta_grande`.

## Limites

- So `http://`. HTTPS nao e suportado (ver `docs/adr/0001-escopo.md`).
- `Transfer-Encoding: chunked` gera erro; nao ha decodificacao.
- O corpo e texto: bytes NUL cortam o corpo.
- O prazo vale por operacao de envio e de recebimento, nao como prazo total. O connect usa 15 s fixos do `net`.
- Redirecionamento so segue `Location` absoluto (`http://`) ou de caminho (`/...`).

## Testes

```
bash pacotes/http-cliente/tests/run.sh
```

Os testes sobem `tests/servidor_falso.ofs` em 127.0.0.1 numa porta livre. Nao usam internet.
