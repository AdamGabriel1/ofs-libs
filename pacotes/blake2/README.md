# blake2

Hash BLAKE2b e BLAKE2s (RFC 7693) em OFS puro, com tamanho de saída variável e chave opcional (MAC).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {blake2}`.

```ofs
attach {F:../lib/blake2.ofs}

core main() {
    echo(blake2s_texto("abc"));
    // MAC de 16 bytes com chave
    forge mac: Blake2Res = blake2b([1, 2, 3], 16, [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]);
    if (mac.ok) { echo(blake2_hex(mac.bytes)); }
}
```

## API

| Função | O que faz |
|---|---|
| `blake2b(dados: Array<stone>, tam: stone, chave: Array<stone>) -> Blake2Res` | BLAKE2b: `tam` bytes de saida (1 a 64), chave de 0 a 64 bytes (lista vazia = sem chave). |
| `blake2s(dados: Array<stone>, tam: stone, chave: Array<stone>) -> Blake2Res` | BLAKE2s: `tam` bytes de saida (1 a 32), chave de 0 a 32 bytes (lista vazia = sem chave). |
| `blake2b_texto(s: obsidian) -> obsidian` | BLAKE2b-512 de um texto, em hexadecimal minusculo. |
| `blake2s_texto(s: obsidian) -> obsidian` | BLAKE2s-256 de um texto, em hexadecimal minusculo. |
| `blake2_hex(b: Array<stone>) -> obsidian` | Bytes em hexadecimal minusculo. |
| `blake2_igual(a: Array<stone>, b: Array<stone>) -> bool` | Compara dois MACs percorrendo todos os bytes, sem parar na primeira diferenca. |

Tipos:

```ofs
monolith Blake2Res { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Limites

- Não passou por revisão de segurança externa e não promete tempo constante. Não use para guardar senhas: para isso existe `senha`.
- Sem cálculo em partes, sal, personalização ou modo árvore.

## Testes

```bash
bash pacotes/blake2/tests/run.sh
```

## Dependências

Nenhum outro pacote.
