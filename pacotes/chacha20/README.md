# chacha20

As duas peças da RFC 8439 separadas, para implementar protocolos que as combinam de outro jeito: a cifra de fluxo ChaCha20 e o autenticador Poly1305, ambos do OpenSSL do sistema. **Para proteger dados, use o pacote `aead`.**

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {chacha20}`.

```ofs
attach {F:../lib/chacha20.ofs}

core main() {
    forge chave: Array<stone> = [];
    while (ofs_array_len(chave) < 32) { ofs_array_push(chave, ofs_array_len(chave)); }
    forge nonce: Array<stone> = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1];   // nunca repita com a mesma chave
    forge c: ChachaRes = chacha20(chave, nonce, 1, [79, 108, 97]);
    if (!c.ok) { echo(c.erro); return; }
    forge d: ChachaRes = chacha20(chave, nonce, 1, c.bytes);
    echo(d.bytes[0]);                                                    // 79
}
```

## API

| Função | O que faz |
|---|---|
| `chacha20(chave: Array<stone>, nonce: Array<stone>, contador: stone, dados: Array<stone>) -> ChachaRes` | Cifra ou decifra (e a mesma operacao). Chave de 32 bytes, nonce de 12 e contador inicial do bloco (0 a 2^32-1). ok=false se os dados fizerem o contador passar de 2^32. |
| `poly1305(chave: Array<stone>, dados: Array<stone>) -> ChachaRes` | Etiqueta Poly1305 de 16 bytes. A chave de 32 bytes so pode ser usada em UMA mensagem. |
| `poly1305_igual(a: Array<stone>, b: Array<stone>) -> bool` | Compara duas etiquetas percorrendo todos os bytes, sem parar na primeira diferenca. |

Tipos:

```ofs
monolith ChachaRes { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Limites

- A cifra sozinha não detecta alteração: quem intercepta pode trocar bits do texto.
- Repetir nonce com a mesma chave revela o conteúdo. Repetir a chave do Poly1305 permite forjar etiquetas.
- Sem revisão de segurança externa. Decisões em [ADR do `aead`](../aead/docs/adr/0001-cifra-sobre-openssl.md).
- No binário nativo, o `ofs build` 3.0.27 ignora `OFS_LINK_LIBS` quando o `llc` está instalado, e o link falha por falta da libcrypto. No interpretador funciona com `OFS_FFI_LIBS`.

## Testes

```bash
bash pacotes/chacha20/tests/run.sh
```

## Dependências

Nenhum outro pacote. `libcrypto` do OpenSSL 1.1.1 ou mais novo
