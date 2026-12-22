# x25519

Troca de chaves X25519 (RFC 7748) sobre o OpenSSL do sistema: gera pares e calcula o segredo compartilhado.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {x25519}`.

```ofs
attach {F:../lib/x25519.ofs}

core main() {
    forge ana: X25519Par = x25519_gerar();
    forge bia: X25519Par = x25519_gerar();
    // cada lado envia so a chave publica
    forge s1: X25519Segredo = x25519_segredo(ana.privada, bia.publica);
    forge s2: X25519Segredo = x25519_segredo(bia.privada, ana.publica);
    echo(s1.ok && s2.ok && s1.bytes[0] == s2.bytes[0]);   // true
}
```

## API

| Função | O que faz |
|---|---|
| `x25519_par(privada: Array<stone>) -> X25519Par` | Par a partir de uma chave privada de 32 bytes ja existente. |
| `x25519_gerar() -> X25519Par` | Par novo, com chave privada da fonte aleatoria do sistema. |
| `x25519_segredo(privada: Array<stone>, publica: Array<stone>) -> X25519Segredo` | Segredo compartilhado de 32 bytes entre a sua chave privada e a publica do outro lado. ok=false se a publica for de ordem baixa (o resultado seria zero). |

Tipos:

```ofs
monolith X25519Par { ok: bool  erro: obsidian  privada: Array<stone>  publica: Array<stone> }
monolith X25519Segredo { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Limites

- Não autentica: sem assinar as chaves públicas (`ed25519`), um intermediário pode se passar pelos dois lados.
- O segredo bruto não deve ser usado direto como chave. Derive antes, por exemplo com `blake2` com chave ou HKDF.
- Sem revisão de segurança externa. Decisões em [ADR do `aead`](../aead/docs/adr/0001-cifra-sobre-openssl.md).
- No binário nativo, o `ofs build` 3.0.27 ignora `OFS_LINK_LIBS` quando o `llc` está instalado, e o link falha por falta da libcrypto. No interpretador funciona com `OFS_FFI_LIBS`.

## Testes

```bash
bash pacotes/x25519/tests/run.sh
```

## Dependências

Nenhum outro pacote. `libcrypto` do OpenSSL 1.1.1 ou mais novo
