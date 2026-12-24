# paseto

Cria e confere tokens PASETO v4.public: uma alternativa ao JWT sem escolha de algoritmo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {paseto}`.

```ofs
attach {F:../lib/paseto.ofs}

core main() {
    forge c: PasetoChaves = paseto_chaves();
    forge token: obsidian = paseto_assina(c.segredo, "{\"sub\":\"ana\",\"exp\":\"2099-01-01T00:00:00Z\"}");
    forge r: PasetoRes = paseto_confere(c.publica, token);
    if (r.ok && paseto_no_prazo(r.mensagem, 1700000000) == "") { echo(r.mensagem); }
}
```

## API

| Função | O que faz |
|---|---|
| `paseto_chaves() -> PasetoChaves` | Par de chaves novo. O segredo (32 bytes) assina; a publica confere e pode ser distribuida. |
| `paseto_assina(segredo: obsidian, mensagem: obsidian, rodape: obsidian = "", implicito: obsidian = "") -> obsidian` | Token v4.public com a `mensagem` (normalmente JSON com "exp"). `rodape` vai no token, em claro, por exemplo com o id da chave. `implicito` nao vai no token, mas entra na assinatura: quem confere precisa informar o mesmo. "" se o segredo for invalido. |
| `paseto_confere(publica: obsidian, token: obsidian, implicito: obsidian = "") -> PasetoRes` | Confere a assinatura e devolve a mensagem e o rodape. Nao olha as datas: chame paseto_no_prazo em seguida. |
| `paseto_no_prazo(mensagem: obsidian, agora: stone) -> obsidian` | Olha as datas "exp" e "nbf" da mensagem JSON ja conferida. Devolve "" se vale agora ou o motivo. Sem "exp" a mensagem e recusada: token eterno costuma ser engano. |

Tipos:

```ofs
monolith PasetoChaves { ok: bool  segredo: obsidian  publica: obsidian }
monolith PasetoRes { ok: bool  erro: obsidian  mensagem: obsidian  rodape: obsidian }
```

## Limites

- Só roda com `ofs run`: o `ofs build` não liga a libcrypto (limite que vem do pacote `ed25519`).
- Só v4.public. Não há v4.local (cifrado) nem PASERK.
- O conteúdo fica legível para quem tiver o token: não ponha segredos.
- Usa a libcrypto do OpenSSL, pelo pacote `ed25519`: rode com `OFS_FFI_LIBS=libcrypto.so.3`.
- Confere os vetores oficiais, mas não passou por auditoria de segurança externa.

## Testes

```bash
bash pacotes/paseto/tests/run.sh
```

## Dependências

- `ed25519`
