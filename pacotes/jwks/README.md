# jwks

Confere tokens JWT assinados com RS256 ou ES256 usando as chaves públicas que o provedor publica (JWKS). É o que falta para validar o `id_token` de um login OpenID Connect, em conjunto com o pacote `oauth2`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Usa endereços fictícios, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque os
`attach` por `attach {jwks}`.

```ofs
attach {F:../lib/jwks.ofs}
attach {F:../../https-cliente/lib/https_cliente.ofs}
attach {chrono}

core main() {
    // o endereco vem do campo jwks_uri em /.well-known/openid-configuration do provedor; guarde o resultado por algumas horas
    forge j: Jwks = jwks_le(https.obter("https://contas.exemplo/jwks", [], 10000).corpo);
    if (!j.ok) { quake j.erro; }
    forge id_token: obsidian = "...";    // t.id_token do pacote oauth2
    forge r: JwksRes = jwks_confere(id_token, j, "https://contas.exemplo", "id-do-meu-cliente", chrono.unix());
    if (r.ok) { echo("entrou: " + r.sujeito); } else { echo(r.erro); }    // "chave desconhecida": baixe o JWKS de novo, o provedor troca as chaves
}
```

Precisa do OpenSSL 3 do sistema: `export OFS_LINK_LIBS="-lssl -lcrypto"` e `OFS_FFI_LIBS="libssl.so.3:libcrypto.so.3"`. O `jwks` usa só a `libcrypto`; a `libssl` é do `https-cliente` do exemplo.

## API

| Função | O que faz |
|---|---|
| `jwks_le(texto: obsidian) -> Jwks` | Le o documento de chaves do provedor. Chaves de outros tipos ou usos sao ignoradas; ok=false se nao sobrar nenhuma. |
| `jwks_confere(token: obsidian, j: Jwks, emissor: obsidian, publico: obsidian, agora: stone, folga: stone = 60) -> JwksRes` | Confere assinatura, emissor ("iss"), publico ("aud", o id do seu cliente no provedor) e validade. `agora` em segundos Unix; `folga` cobre relogios desacertados. `emissor` e `publico` sao obrigatorios: sem eles, um token emitido para outro site seria aceito no seu. O nonce, se usado, confira no payload. |

Tipos:

```ofs
monolith JwksChave { kid: obsidian  alg: obsidian  der: Array<stone> }
monolith Jwks { ok: bool  erro: obsidian  chaves: Array<JwksChave> }
monolith JwksRes { ok: bool  erro: obsidian  payload: obsidian  sujeito: obsidian }
```

## Limites

- Só verifica; não assina tokens.
- RS256 (RSA de 2048 a 8192 bits) e ES256. Outros algoritmos, inclusive `none` e HS256, são recusados.
- Não baixa nem guarda o JWKS: use o `https-cliente`, guarde por algumas horas e baixe de novo no erro `chave desconhecida`.
- Não confere o `nonce` nem o `at_hash`: se o seu fluxo usa, confira no `payload`.
- Testado com chaves e assinaturas geradas pelo `openssl`, não com um provedor de verdade.

## Testes

```bash
bash pacotes/jwks/tests/run.sh
```

## Dependências

`jwt`.
