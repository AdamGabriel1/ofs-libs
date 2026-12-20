# ed25519

Assinaturas digitais Ed25519 (RFC 8032) sobre o OpenSSL do sistema — o mesmo
desenho do `https-cliente`: **nenhuma criptografia escrita aqui**; as operações
de curva, o SHA-512 e a validação acontecem dentro do OpenSSL (`EVP_*`), ligado
em runtime por `OFS_FFI_LIBS=libcrypto.so.3`.

> **Canal beta; não marque estável.** O pacote precisa de revisão
> independente (a curva, os casos-limite e o tratamento de segredo) antes de
> sair do beta. Código de binding não garante, por si só, execução em tempo
> constante: a garantia vem do OpenSSL (implementação com proteção contra
> timing para dados secretos), e a fragilidade aqui seria o ponteiro de
> função — uma auditoria externa deve confirmar o encadeamento chamado por
> chamada.

## Uso

```ofs
attach {F:caminho/para/ed25519/lib/ed25519.ofs}

forge ch: EdChaves = ed25519_gerar_chaves();            // semente aleatoria
forge d: EdChaves = ed25519_publico_de(ch.segredo);     // deriva a publica
forge msg: Array<stone> = [104, 101, 108, 108, 111];    // bytes 0..255
forge ass: EdAssinatura = ed25519_assinar(ch.segredo, msg);
if (ed25519_verificar(ch.publico, ass.assinatura, msg)) { /* valida */ }
```

## API

| Função | Saída |
|---|---|
| `ed25519_gerar_chaves()` | `EdChaves { ok, erro, segredo[32], publico[32] }` |
| `ed25519_publico_de(segredo)` | `EdChaves` com a pública derivada |
| `ed25519_assinar(segredo, mensagem)` | `EdAssinatura { ok, erro, assinatura[64] }` |
| `ed25519_verificar(publico, assinatura, mensagem)` | `bool` |

Entradas fora do formato (semente ≠ 32 bytes, chave ≠ 32, assinatura ≠ 64,
bytes fora de 0..255) são recusadas com erro claro — a assinatura nunca é
emitida parcial. `ed25519_verificar` devolve `false` para assinatura adulterada,
mensagem ou chave trocada. Para ponto inválido (y ≥ p) e S ≥ L, a rejeição
deve vir do OpenSSL (RFC 8032 §5.1.7), mas **não está verificada**: os testes
dão `false`, sem conseguir isolar esse motivo (não há assinatura válida com
esses casos para comparar).

A semente de `ed25519_gerar_chaves` vem do `random` da stdlib
(`random.secure_bytes`, getrandom(2)); a derivação e o clamp acontecem no
OpenSSL.

## Testes

```
bash pacotes/ed25519/tests/run.sh
```

27 checagens, sem internet: **os três primeiros vetores oficiais do
RFC 8032 §7.1** (TEST 1 mensagem vazia, TEST 2 `0x72`, TEST 3 `af82`) —
chave pública derivada, assinatura byte a byte e verificação —, rejeição de
adulteração de assinatura, mensagem/chave trocada (ponto inválido e S ≥ L só são checados como `false`),
erros de entrada (semente curta, byte 256), geração de chaves (tamanho,
faixa, duas gerações distintas), rodada assinar/verificar com chave gerada,
consistência de derivação e tamanhos errados de chave/assinatura.

## O que não faz

- Sem Ed448, sem X25519 (troca de chaves), sem Ed25519ph/Ed25519ctx
  (pré-hash e contexto — o modo puro do RFC §5.1 basta para mensagens curtas;
  mensagens grandes pagam o hash interno do OpenSSL do mesmo jeito).
- Sem serialização PEM/DER: chaves em bytes crus (raw), o formato do RFC 8032.
- Sem derivação HD/bip32, sem operações em lote (batch).
- Sem promessa de tempo constante do PROPRIO codigo (ver o aviso no topo).

## Dependências

Nenhuma de pacote. OpenSSL via `OFS_FFI_LIBS` (runtime, como o
`https-cliente`) e stdlib `random` (semente). O `sha512` do registro ficou
fora: o hash da assinatura acontece dentro do OpenSSL — declarar a
dependência seria artificial (registrado no ADR 0001).

Decisões: `docs/adr/0001-openssl-em-vez-de-aritmetica-propria.md`.
