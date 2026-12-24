# https-cliente

> **Fora do registro.** Este pacote nao esta em `registry.json`, nao tem release e nao foi publicado.
> Status: codigo escrito, testes nao executados neste ambiente (ver Testes).

Cliente HTTPS/1.1 em OFS para APIs TLS (ex.: APIs de LLM). Estende o `http-cliente` (reusa URL,
cabecalhos, prazo e interpretacao da resposta). A criptografia e o OpenSSL do sistema, chamado pelo Rift
(`extern vein`); nada de criptografia escrita a mao.

## Uso

Link: `OFS_LINK_LIBS="-lssl -lcrypto"`.

```ofs
attach {F:lib/https_cliente.ofs}

forge cabs: Array<obsidian> = [];
ofs_array_push(cabs, "Authorization: Bearer <chave>");
forge r: HttpResposta = https.obter("https://api.exemplo.test/v1/modelos", cabs, 10000);
if (r.ok) {
    echo(ofs_stone_to_obsidian(r.status) + " " + r.corpo);
} else {
    echo("erro: " + r.erro);
}
```

## Funcoes

| Funcao | Descricao |
|---|---|
| `https.url(texto)` | Interpreta `https://host[:porta][/caminho]` (`HttpUrl`), porta padrao 443 |
| `https.obter(url, cabs, ms)` | GET |
| `https.enviar(url, corpo, cabs, ms)` | POST com `Content-Length` automatico |
| `https.obter_ca(url, cabs, ms, arquivo_ca)` | GET que tambem confia na CA do PEM `arquivo_ca` (vazio = so o sistema) |
| `https.enviar_ca(url, corpo, cabs, ms, arquivo_ca)` | POST com a CA extra |

`HttpResposta` e o do `http-cliente`. Como la, `ok = true` so quer dizer que a resposta HTTP foi lida;
cheque `status`. Erros em `erro`: `url_invalida`, `timeout_invalido`, `conexao`, `prazo_invalido`,
`cabecalho_invalido`, `tls_contexto`, `tls_ca` (PEM da CA nao carregou), `tls_handshake` (inclui certificado
recusado), `envio`, `resposta_grande`, `resposta_invalida`,
`chunked_invalido`, `transferencia_nao_suportada`.

## Seguranca

- Certificado verificado com a cadeia do sistema (`SSL_set_default_verify_paths`, `SSL_VERIFY_PEER`).
- Nome do host verificado (`SSL_set1_host`) e enviado no SNI.
- Cabecalhos com CR/LF ou `Content-Length` do chamador sao recusados.

## Limites

- Linux only (herdado do `http-cliente`: constantes de socket do Linux).
- Sem redirecionamento: 3xx volta como resposta, com `status`.
- Sem keep-alive; todo pedido envia `Connection: close`.
- `Transfer-Encoding: chunked` e decodificado pelo `http-cliente`; outra codificacao de transferencia gera erro.
- Corpo textual; bytes NUL cortam o corpo.
- Resposta limitada a 16 MiB (`http.max_resposta`), sem crescimento de buffer.
- Sem `close_notify` o fim da resposta e aceito; um prazo vencido pode truncar a resposta sem erro.
- O connect usa o prazo fixo de 15 s do `net`.
- CA extra so por `*_ca` (PEM, somada ao armazem do sistema); sem pinning.
  shortcut: CA extra por arquivo e sem pinning, quando for preciso fixar um certificado ou carregar CA por bytes.

## Testes

```
bash pacotes/https-cliente/tests/run.sh
```

Sem internet: validacao de URL, esquema `http://` recusado, prazo 0, `Content-Length` recusado e
conexao recusada em `127.0.0.1:1`. TLS real: `run.sh` gera um certificado autoassinado novo (SAN
`localhost` e `127.0.0.1`) num diretorio temporario, sobe `tests/servidor_tls.py` em `127.0.0.1` com
porta livre e mata o servidor ao fim. Confere resposta com a CA, falha `tls_handshake` sem a CA e `tls_ca`
para arquivo inexistente.
