# multipart

Parser de `multipart/form-data` para OFS: lê uploads de arquivos sobre bytes. Não depende do ofsweb: recebe o `Content-Type` (texto) e o corpo como `Array<stone>` de bytes.

- Partes com `nome`, `filename`, `content_type` e conteúdo em bytes (NUL e 0xFF preservados).
- Limites obrigatórios por parte (`max_parte`) e total (`max_total`), em bytes.
- Erros em `MultipartResultado` (`ok = false`, `erro`): boundary ausente, corpo truncado, parte ou total acima do limite.

## Uso

```ofs
attach {F:lib/multipart.ofs}

core main() {
    forge ct: obsidian = "multipart/form-data; boundary=XYZ";
    forge corpo: Array<stone> = [];
    // bytes do corpo: no ofsweb, use ofsweb.body_byte(req, i) para i de 0 a body_len-1
    forge r: MultipartResultado = multipart.parse(ct, corpo, 1048576, 4194304);
    if (!r.ok) {
        echo(r.erro);
        return;
    }
    forge i = 0;
    while (i < ofs_array_len(r.partes)) {
        forge p: MultipartParte = ofs_array_get(r.partes, i);
        echo(p.nome);
        i = i + 1;
    }
}
```

`multipart.boundary(ct)` devolve só o boundary (`""` se ausente).

## Uso com ofsweb

O ofsweb entrega o corpo por `body_byte`/`body_len`, e o cabeçalho por `header`. Monte o array assim e passe ao parser:

```ofs
attach {F:lib/multipart.ofs}

vein upload(req: Request) -> Response {
    forge corpo: Array<stone> = [];
    forge i = 0;
    while (i < ofsweb.body_len(req)) {
        ofs_array_push(corpo, ofsweb.body_byte(req, i));
        i = i + 1;
    }
    forge r: MultipartResultado = multipart.parse(ofsweb.header(req, "Content-Type"), corpo, 1048576, 4194304);
    if (!r.ok) { return ofsweb.text(400, r.erro); }
    return ofsweb.text(200, "ok");
}
```

Lembre-se: o ofsweb limita o corpo a 64 KiB por padrão (`limits`), então um upload maior que isso não chega ao handler.

## Limites e fora do escopo (0.1.0)

- Nomes de campo e `filename` em UTF-8 viram `?` (cabeçalhos passam por ASCII).
- Cabeçalhos de cada parte (o bloco entre o delimitador e a linha em branco) são limitados a 8192 bytes; acima disso o parser devolve `erro` "cabecalhos da parte acima do limite de 8192 bytes".
- `filename` vem do cliente: antes de usar em caminho, passe por `multipart.nome_seguro`, que devolve só o último componente, sem caracteres de controle nem ponto inicial (pode devolver vazio).
- Parte sem a linha em branco depois dos cabeçalhos é recusada.
- Parâmetro com `;` dentro de aspas (ex.: `filename="a;b.txt"`) é cortado no `;`: limite conhecido, o `;` é tratado como separador.
- Sem `multipart/mixed`, sem `Content-Transfer-Encoding`, sem streaming, sem gravação em disco.
- Ver `docs/adr/0001-escopo.md`.

## Testes

```bash
bash tests/run.sh
```

Requer o `ofs` no `PATH` (`/usr/bin/ofs`).
