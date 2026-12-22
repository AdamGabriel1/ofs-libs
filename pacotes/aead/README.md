# aead

Cifra autenticada sobre o OpenSSL do sistema: ChaCha20-Poly1305 (RFC 8439) e AES-256-GCM. `aead_selar` sorteia o nonce e o guarda junto do resultado; `aead_deselar` só devolve o texto se a etiqueta conferir.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {aead}`.

```ofs
attach {F:../lib/aead.ofs}

core main() {
    forge chave: Array<stone> = aead_chave();
    forge contexto: Array<stone> = [1];                       // autenticado, mas nao cifrado
    forge s: AeadRes = aead_selar("chacha20-poly1305", chave, [79, 108, 97], contexto);
    if (!s.ok) { echo(s.erro); return; }
    echo(ofs_array_len(s.bytes));                             // 31 = nonce 12 + 3 + etiqueta 16
    forge a: AeadRes = aead_deselar("chacha20-poly1305", chave, s.bytes, contexto);
    echo(a.ok);                                               // true
    s.bytes[12] = s.bytes[12] ^ 1;
    echo(aead_deselar("chacha20-poly1305", chave, s.bytes, contexto).erro);   // autenticacao falhou
}
```

## API

| Função | O que faz |
|---|---|
| `aead_chave() -> Array<stone>` | Chave nova de 32 bytes, da fonte aleatoria do sistema. |
| `aead_selar(alg: obsidian, chave: Array<stone>, dados: Array<stone>, aad: Array<stone>) -> AeadRes` | Cifra com nonce sorteado e devolve nonce (12) + cifrado + etiqueta (16). `alg`: "chacha20-poly1305" ou "aes-256-gcm". `aad` e autenticado mas nao cifrado (lista vazia se nao houver). |
| `aead_deselar(alg: obsidian, chave: Array<stone>, selado: Array<stone>, aad: Array<stone>) -> AeadRes` | Abre o que `aead_selar` devolveu. ok=false com "autenticacao falhou" se a chave, o aad ou qualquer byte for diferente; nesse caso nao devolve nada do texto. |
| `aead_cifrar(alg: obsidian, chave: Array<stone>, nonce: Array<stone>, dados: Array<stone>, aad: Array<stone>) -> AeadRes` | Cifra com o nonce dado (12 bytes) e devolve cifrado + etiqueta. So para protocolos que definem o nonce; repetir nonce com a mesma chave quebra a cifra. |
| `aead_decifrar(alg: obsidian, chave: Array<stone>, nonce: Array<stone>, cifrado: Array<stone>, aad: Array<stone>) -> AeadRes` | Decifra o que `aead_cifrar` devolveu, conferindo a etiqueta. |

Tipos:

```ofs
monolith AeadRes { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Notas

- Com nonce sorteado de 96 bits, troque a chave antes de 2³² mensagens (limite do NIST SP 800-38D para o GCM).

## Limites

- Sem revisão de segurança externa do código que liga a OFS ao OpenSSL. Leia [`docs/adr/0001-cifra-sobre-openssl.md`](docs/adr/0001-cifra-sobre-openssl.md) antes de usar em produção.
- Os buffers com a chave e o texto claro são zerados antes de liberar, mas os `Array<stone>` da OFS não.
- A mensagem inteira fica na memória; não há modo em partes.
- No binário nativo, o `ofs build` 3.0.27 ignora `OFS_LINK_LIBS` quando o `llc` está instalado, e o link falha por falta da libcrypto. No interpretador funciona com `OFS_FFI_LIBS`.

## Testes

```bash
bash pacotes/aead/tests/run.sh
```

## Dependências

Nenhum outro pacote. `libcrypto` do OpenSSL 1.1.1 ou mais novo
