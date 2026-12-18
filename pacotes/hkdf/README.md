# hkdf

Derivação de chaves HKDF (RFC 5869) sobre HMAC-SHA-256: `extract` (IKM + salt →
PRK) e `expand` (PRK + info → OKM), mais `derive` que encadeia os dois.

Depende de `hmac` (ofs-libs), que expõe `hmac_sha256_raw` sobre bytes crus.

## Uso

```ofs
attach {F:caminho/para/hkdf/lib/hkdf.ofs}

// salt, ikm e info entram como buffer + comprimento (podem ter byte 0);
// saídas em hex minúsculo, que é o que o obsidian carrega sem perda.
forge prk: obsidian = hkdf_extract(salt, 13, ikm, 22);     // 32 bytes em hex
forge okm: obsidian = hkdf_expand(prk, info, 10, 42);       // 42 bytes em hex
forge direto: obsidian = hkdf_derive(salt, 13, ikm, 22, info, 10, 42);
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `hkdf_extract(salt, nsalt, ikm, nikm)` | buffers + comprimentos | PRK em hex (64 dígitos) |
| `hkdf_expand(prk, info, ninfo, tamanho)` | PRK hex, buffer de info, tamanho em bytes | OKM em hex |
| `hkdf_derive(salt, nsalt, ikm, nikm, info, ninfo, tamanho)` | tudo junto | OKM em hex |

- Salt e info podem ser `null`/comprimento 0 (vazios); salt vazio equivale à
  chave de zeros, como o RFC 5869 define (verificado pelo caso de teste 3).
- `prk` entra como os 64 dígitos hex que `hkdf_extract` devolve.
- `tamanho`: 1..8160 bytes (255 × 32, o máximo do RFC para SHA-256).

## Erros

Parâmetro inválido (PRK fora de 64 dígitos ou com dígito hex inválido, tamanho
fora de 1..8160, comprimento negativo) para o programa com `quake` e mensagem
clara — nada parcial é gravado. Erro de programação para imediatamente, no
estilo do pacote `hmac`.

## Testes

```
bash pacotes/hkdf/tests/run.sh
```

18 checagens, com os **três vetores oficiais da RFC 5869 (Apendice A)** — casos
1 ( básico), 2 (entradas de 80 bytes) e 3 (salt e info vazios) — conferindo
PRK e OKM, além da composição `derive = extract + expand`, prefixo de blocos
(L=32 ⊂ L=64) e os erros.

## O que não faz

- Só SHA-256: sem SHA-1/SHA-512 nem outros tamanhos de hash.
- Não gera entropia, não faz troca de chaves nem `skip` de iterações
  (skip-extract do RFC não é exposto).
- Não limita tamanho por política do chamador: só o teto do RFC (8160 bytes).
- Entrada/saída em hex/buffer: sem suporte a obsidian cru com byte 0 (o texto
  OFS termina em NUL).

## Dependências

- `hmac` ^0.1.0 (ofs-libs) — `hmac_sha256_raw` sobre bytes crus, `cod_zero` e
  os helpers de byte. Justificativa: é exatamente o HMAC-SHA-256 exigido pela
  RFC 5869, já testado com os vetores do FIPS 180-4 dentro do pacote dele.
