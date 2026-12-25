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

- Remove os acentos latinos mais comuns (`á ç ñ ü ø` etc.), troca `ß æ œ` por `ss ae oe` e ignora marcas combinantes (texto em NFD). Outras letras não ASCII viram `-`.
- Sem limite de palavra: se a primeira palavra já passa do tamanho máximo, o corte é no meio dela.

Licença: Apache 2.0 (`LICENSE`).
