# base58

Codificação Base58 (alfabeto do Bitcoin) e Base58Check, que acrescenta 4 bytes de SHA-256 duplo para detectar erro de digitação.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {base58}`.

```ofs
attach {F:../lib/base58.ofs}

core main() {
    echo(b58_codificar([72, 101, 108, 108, 111]));       // 9Ajdvzr
    forge r: B58Bytes = b58_decodificar("9Ajdvzr");
    if (r.ok) { echo(ofs_array_len(r.bytes)); }           // 5
    echo(b58_decodificar("O0").erro);
    echo(b58_check_codificar([0, 1, 2, 3]));
}
```

## API

| Função | O que faz |
|---|---|
| `b58_codificar(b: Array<stone>) -> obsidian` | Codifica bytes em Base58. Cada byte zero inicial vira "1". Vazio se algum valor estiver fora de 0..255. |
| `b58_decodificar(s: obsidian) -> B58Bytes` | Decodifica Base58. ok=false com caractere fora do alfabeto (0, O, I, l, espaco...). |
| `b58_check_codificar(b: Array<stone>) -> obsidian` | Base58Check: dados + 4 primeiros bytes de SHA-256(SHA-256(dados)). O byte de versao, se houver, e o primeiro de `b`. |
| `b58_check_decodificar(s: obsidian) -> B58Bytes` | Decodifica Base58Check e devolve os dados sem a soma. ok=false se a soma nao conferir. |

Tipos:

```ofs
monolith B58Bytes { ok: bool  erro: obsidian  bytes: Array<stone> }
```

## Limites

- Custo O(n²). Serve para chaves e identificadores, não para arquivos.
- Só o alfabeto do Bitcoin; Ripple e Flickr usam outra ordem.

## Testes

```bash
bash pacotes/base58/tests/run.sh
```

## Dependências

Nenhum outro pacote.
