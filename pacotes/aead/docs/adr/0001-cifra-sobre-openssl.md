# ADR 0001: `aead`, `chacha20` e `x25519` sobre o OpenSSL

## Status

Aceito (canal beta; revisão independente pendente). Vale para os três pacotes.

## Contexto

Os três pacotes lidam com chave secreta. Escrever AES, Poly1305 ou a curva em OFS traria dois riscos: erro
sutil em caso-limite e tempo de execução que depende da chave. O segundo não dá para afastar por
inspeção, porque a linguagem não promete tempo constante nem no interpretador nem no binário nativo.

## Decisão

- Usar a interface EVP da `libcrypto` do sistema, como `ed25519` e `https-cliente` já fazem. Nenhuma primitiva
  com chave secreta é escrita aqui.
- `chacha20` expõe a cifra sem autenticação e diz isso no README. Para proteger mensagens, use `aead`.
- `aead` devolve erro único quando a etiqueta não confere e não entrega o texto parcial.
- `blake2` fica em OFS puro por ser função de resumo com vetores oficiais, e o README avisa que não houve revisão.

## Consequências

- A `libcrypto` 1.1.1 ou mais nova precisa existir no sistema.
- O que os pacotes precisam acertar é a ligação com o OpenSSL: tamanhos, retornos e liberação de memória. É isso
  que os testes cobrem, com os vetores das RFCs.
- Falta revisão por alguém de fora antes de uso em produção.
