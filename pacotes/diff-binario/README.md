# diff-binario

Gera e aplica remendos binários: a nova versão é descrita como cópias de trechos da antiga mais o que é novo. O remendo guarda tamanho e CRC-32 das duas pontas e é recusado se algo não bater.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {diff_binario}`.

```ofs
attach {F:../lib/diff_binario.ofs}

vein bytes_de(s: obsidian) -> Array<stone> {
    forge r: Array<stone> = [];
    forge i: stone = 0;
    while (i < ofs_str_len(s)) { ofs_array_push(r, ofs_str_char_at(s, i)); i = i + 1; }
    return r;
}

core main() {
    forge v1: Array<stone> = bytes_de("versao 1 do arquivo, com um texto longo o bastante para render copias");
    forge v2: Array<stone> = bytes_de("versao 2 do arquivo, com um texto longo o bastante para render boas copias");
    forge r: DiffRes = diffbin_gera(v1, v2, 8);
    forge s: DiffResumo = diffbin_resumo(r.bytes);
    echo("" + s.copiados + " bytes copiados, " + s.inseridos + " novos");
    forge n: DiffRes = diffbin_aplica(v1, r.bytes);
    echo(n.ok && ofs_array_len(n.bytes) == ofs_array_len(v2));    // true
}
```

## API

| Função | O que faz |
|---|---|
| `diffbin_gera(antiga: Array<stone>, nova: Array<stone>, bloco: stone = 16) -> DiffRes` | Gera o remendo de `antiga` para `nova`. `bloco` e o menor trecho procurado, de 4 a 4096 bytes: menor acha mais coincidencias e gasta mais. |
| `diffbin_aplica(antiga: Array<stone>, remendo: Array<stone>) -> DiffRes` | Reconstroi a nova a partir da antiga e do remendo. ok=false, sem bytes, se a antiga nao for a original ou o remendo estiver corrompido. |
| `diffbin_resumo(remendo: Array<stone>) -> DiffResumo` | Quantas copias e insercoes o remendo tem, e os tamanhos envolvidos, sem aplicar. |

Tipos:

```ofs
monolith DiffRes { ok: bool  erro: obsidian  bytes: Array<stone> }
monolith DiffResumo { ok: bool  erro: obsidian  copias: stone  copiados: stone  insercoes: stone  inseridos: stone  tam_antiga: stone  tam_nova: stone }
monolith _DiffLe { b: Array<stone>  pos: stone  ok: bool }
```

## Limites

- O formato é próprio, sem compatibilidade com bsdiff, xdelta ou VCDIFF.
- O remendo não é comprimido. Passe por `compressao` se precisar.
- O CRC detecta erro acidental. Se o remendo vem de terceiros, assine-o.

## Testes

```bash
bash pacotes/diff-binario/tests/run.sh
```

## Dependências

Pacotes: `crc`.
