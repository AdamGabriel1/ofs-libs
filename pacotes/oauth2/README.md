# oauth2

Entrar com conta de terceiros (Google, GitHub e outros) por OAuth 2.0, com o fluxo authorization code e PKCE.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {oauth2}`.

```ofs
attach {F:../lib/oauth2.ofs}

core main() {
    forge c: O2Cliente = o2_cliente("https://accounts.google.com/o/oauth2/v2/auth", "https://oauth2.googleapis.com/token",
        "id-do-cliente", "segredo-do-ambiente", "https://app.exemplo.com/volta", "openid email");
    // 1. mande o navegador para p.url e guarde p.estado e p.verificador na sessao
    forge p: O2Pedido = o2_inicia(c);
    // 2. na rota /volta, confira a query recebida
    forge v: O2Volta = o2_volta("code=abc&state=" + p.estado, p.estado);
    echo(v.ok);    // true
    // 3. troque o codigo pelos tokens
    // forge t: O2Token = o2_troca(c, v.codigo, p.verificador);
}
```

Precisa do OpenSSL do sistema: `OFS_FFI_LIBS="libssl.so.3:libcrypto.so.3"` no `ofs run`. No `ofs build` a
variável é `OFS_LINK_LIBS="-lssl -lcrypto"`, mas o `ofs` 3.0.11 e o 3.0.27 a ignoram no Linux quando ligam com o
`ld`, e a ligação falha.

## API

| Função | O que faz |
|---|---|
| `o2_cliente(autorizacao: obsidian, token: obsidian, id: obsidian, segredo: obsidian, retorno: obsidian, escopo: obsidian) -> O2Cliente` | Dados do cliente. `autorizacao` e `token` sao os enderecos do provedor; `retorno` e o seu endereco cadastrado nele. |
| `o2_desafio(verificador: obsidian) -> obsidian` | Desafio PKCE S256: base64url do SHA-256 do verificador. |
| `o2_inicia(c: O2Cliente) -> O2Pedido` | Comeca o login: endereco para onde mandar o navegador, com estado e verificador novos e secretos. |
| `o2_volta(query: obsidian, estado: obsidian) -> O2Volta` | Le a query string com que o navegador voltou (sem o "?"). Estado diferente do guardado e recusado: e a defesa contra CSRF no login. |
| `o2_le_token(status: stone, corpo: obsidian) -> O2Token` | Interpreta a resposta do endpoint de token. Serve tambem se voce fizer o pedido com outro cliente HTTP. |
| `o2_troca(c: O2Cliente, codigo: obsidian, verificador: obsidian, ms: stone = 10000, ca: obsidian = "") -> O2Token` | Troca o codigo da volta pelos tokens. `ca` e um PEM de autoridade extra, para servidores internos. O endereco de token precisa ser https. |
| `o2_renova(c: O2Cliente, renovacao: obsidian, ms: stone = 10000, ca: obsidian = "") -> O2Token` | Pede um token novo com o de renovacao. Se a resposta trouxer outro `renovacao`, guarde esse no lugar do antigo. |

Tipos:

```ofs
monolith O2Cliente { autorizacao: obsidian  token: obsidian  id: obsidian  segredo: obsidian  retorno: obsidian  escopo: obsidian  basico: bool }
monolith O2Pedido { url: obsidian  estado: obsidian  verificador: obsidian }
monolith O2Volta { ok: bool  erro: obsidian  codigo: obsidian }
monolith O2Token { ok: bool  erro: obsidian  acesso: obsidian  tipo: obsidian  renovacao: obsidian  escopo: obsidian  id_token: obsidian  expira: stone }
```

## Limites

- A assinatura do `id_token` do OpenID Connect não é conferida aqui: use o pacote `jwks`.
- O parâmetro `iss` da volta (RFC 9207) não é conferido: com mais de um provedor, use um endereço de retorno para cada um.
- Retorno com bytes UTF-8 na query é recusado, limite do pacote `url`.
- Sem fluxo de dispositivo nem client credentials.
- Testado contra um servidor falso; **ainda não foi testado com um provedor de verdade.**

## Testes

```bash
bash pacotes/oauth2/tests/run.sh
```

## Dependências

Pacotes: `codificacao`, `https-cliente`, `url`.
