# slug

Transforma texto em slug de URL: minúsculas, sem acentos, qualquer sequência de caracteres não alfanuméricos vira um único `-`, sem `-` no início ou no fim.

- Código: `lib/`. Entrada: `lib/slug.ofs`.
- Testes: `bash pacotes/slug/tests/run.sh`.
- Estado: beta. Sem dependências.

## Uso

```
attach {F:lib/slug.ofs}
slug("Olá, Mundo!")                 // "ola-mundo"
slug("  --Açúcar & café--  ")        // "acucar-cafe"
slug_max("ola mundo cruel", 12)     // "ola-mundo"
```

`slug_max(s, tamanho)` corta no último `-` que cabe no limite; `tamanho <= 0` não corta.

## Limites

- A tabela de remoção de acentos cobre só o alfabeto latino comum do português: `áàâãéêíóôõúç` e as maiúsculas correspondentes. Outras letras acentuadas (ü, ñ, ø, letras de outros alfabetos) não são transliteradas e viram `-`.
- Sem limite de palavra: se a primeira palavra já passa do tamanho máximo, o corte é no meio dela.

Licença: Apache 2.0 (`LICENSE`).
