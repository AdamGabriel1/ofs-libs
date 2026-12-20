# ADR 0001: OpenSSL via EVP em vez de aritmética própria de curva

## Status

Aceito (canal beta; revisão independente pendente).

## Contexto

O pedido pedia Ed25519 com `gerar_chaves`/`assinar`/`verificar`, vetores do
RFC 8032, rejeição de pontos inválidos e o aviso de que o tempo constante não
se garante só pelo código. Duas rotas eram possíveis:

1. Escrever a aritmética de campo (2^255-19), as operações de ponto e o
   SHA-512 em OFS — possível, mas com risco real de bug sutil em caso-limite e
   **garantia de tempo constante impossível de afirmar** (o interpretador
   não é auditável nesse quesito por inspeção).
2. Ligar o OpenSSL do sistema pelo Rift (`EVP_*`), o desenho que o
   `https-cliente` já consagra no repositório: "sem criptografia escrita
   aqui".

## Decisão

- Rota 2: `EVP_PKEY_new_raw_private_key`/`new_raw_public_key` com
  `EVP_PKEY_ED25519` (NID 1087), `EVP_MD_CTX` com `EVP_DigestSign` /
  `EVP_DigestVerify` one-shot. Chaves em bytes crus do RFC 8032.
- A semente vem do `random` da stdlib (`secure_bytes` → hex → 32 bytes); o
  clamp e a derivação da pública ficam no OpenSSL.
- Rejeições do RFC 8032 §5.1.7 (ponto inválido, S ≥ L) esperadas do
  OpenSSL, mas não verificadas isoladamente por teste; a API devolve
  `false`/erro claro e nunca assina parcial.
- O `sha512` do registro ficou fora: o hash roda dentro do OpenSSL; a
  dependência declarada não traria código usado.
- Vetores oficiais do §7.1 (TEST 1–3) transcritos para o teste — a derivação
  e a assinatura batem byte a byte com o RFC, conferidos também contra a
  biblioteca `cryptography` do Python na preparação do pacote.

## Consequências

- A corretude criptográfica efetiva é a do OpenSSL do sistema; o que este
  pacote precisar acertar (e testa) é o encadeamento do EVP, a validação de
  entrada e a conversão de bytes.
- Nada em tempo constante é prometido DO PROPRIO CÓDIGO — o README e este ADR
  dizem isso em letra grande; a revisão independente pedida no beta deve
  conferir o encadeamento e o manuseio de buffers com segredo.
- Se um dia houver motivo para aritmética própria (dependência do OpenSSL
  fora de cena), os testes com os vetores do RFC 8032 já estão prontos para
  segurar a troca.
