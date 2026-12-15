# senha

PBKDF2-HMAC-SHA256 (RFC 8018) para derivar e verificar senhas.

- Código: `lib/`. Entrada: `lib/senha.ofs`. Depende de `hmac`, `hex` e `codificacao`.
- Testes: `bash pacotes/senha/tests/run.sh`.
- Licença: Apache 2.0.

## Uso

- `senha_deriva(senha, sal, iteracoes, tamanho)`: devolve `tamanho` bytes (`*stone`). Quem chama libera com `ofs_free`.
- `senha_verifica(senha, sal, iteracoes, esperado)`: `esperado` é hex minúsculo com exatamente 64 caracteres (32 bytes); outro tamanho devolve falso. Compara com `hmac_igual_ct`.

Política: `iteracoes >= 600000` (`senha_iteracoes_min()`) e `sal` com pelo menos 16 bytes (`senha_sal_min()`). Em `senha_deriva`, valor abaixo do piso encerra o programa (`quake`). Em `senha_verifica`, abaixo do piso devolve falso, sem derivar.

- `senha_pbkdf2_bruto(...)`: PBKDF2 sem política, só para vetores de interoperabilidade. Não use para guardar senhas.

Custo: uma derivação de 600000 iterações leva cerca de 3 minutos no `ofs` atual (medido com cache do ofs ligado; com `OFS_CRYSTALLIZE=0`, usado pelas suítes, passa de 15 minutos). Por isso o vetor de 600000 não roda na suíte: ele foi conferido à mão (`3257cf76e56a9cc4e3afa561c3fd4daa6952b61e91c4e365955121042cfb94a2`, igual ao `hashlib.pbkdf2_hmac`).
O sal aleatório é responsabilidade do chamador (ex.: `random.secure_bytes`).
