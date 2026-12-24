# protobuf

Lê e escreve mensagens no formato binário do Protocol Buffers, campo a campo, sem compilador de `.proto`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {protobuf}`.

```ofs
attach {F:../lib/protobuf.ofs}

// message Pessoa { string nome = 1; int32 idade = 2; }
core main() {
    forge b: Array<stone> = [];
    pb_texto(b, 1, "Ana");
    pb_inteiro(b, 2, 30);

    forge l: PbLeitor = pb_leitor(b);
    forge c: PbCampo = pb_le(l);
    while (c.ok && !c.fim) {
        if (c.numero == 1) { forge t: PbTexto = pb_de_texto(c.bytes); echo(t.valor); }    // Ana
        else if (c.numero == 2) { echo(c.v); }                                           // 30
        c = pb_le(l);
    }
    if (!c.ok) { echo(c.erro); }
}
```

## API

| Função | O que faz |
|---|---|
| `pb_varint_cru(b: Array<stone>, v: stone) -> void` | Varint cru, sem numero de campo. Negativo ocupa 10 bytes. |
| `pb_inteiro(b: Array<stone>, campo: stone, v: stone) -> void` | Campo int32, int64, uint32, uint64 ou enum. |
| `pb_sint(b: Array<stone>, campo: stone, v: stone) -> void` | Campo sint32 ou sint64 (zigzag, curto para negativos). |
| `pb_bool(b: Array<stone>, campo: stone, v: bool) -> void` | Campo bool. |
| `pb_fixo64(b: Array<stone>, campo: stone, v: stone) -> void` | Campo fixed64 ou sfixed64. |
| `pb_fixo32(b: Array<stone>, campo: stone, v: stone) -> void` | Campo fixed32 ou sfixed32 (usa os 32 bits de baixo). |
| `pb_double(b: Array<stone>, campo: stone, v: crystal) -> void` | Campo double. |
| `pb_float(b: Array<stone>, campo: stone, v: crystal) -> void` | Campo float (arredonda para 32 bits). |
| `pb_texto(b: Array<stone>, campo: stone, s: obsidian) -> void` | Campo string. |
| `pb_bytes(b: Array<stone>, campo: stone, d: Array<stone>) -> void` | Campo bytes, mensagem dentro de mensagem ou lista empacotada: monte os bytes em outro array e passe aqui. Valor fora de 0..255 e quake. |
| `pb_inteiros(b: Array<stone>, campo: stone, v: Array<stone>) -> void` | Campo repeated de inteiros, empacotado (padrao do proto3). Lista vazia nao grava nada. |
| `pb_leitor(bytes: Array<stone>) -> PbLeitor` | Leitor no comeco da mensagem. |
| `pb_le(l: PbLeitor) -> PbCampo` | Le o proximo campo. Campo desconhecido pode ser ignorado: basta ler o seguinte. Em erro, ok=false e fim=false. |
| `pb_zigzag(v: stone) -> stone` | Codigo zigzag: 0, -1, 1, -2 viram 0, 1, 2, 3. |
| `pb_de_zigzag(v: stone) -> stone` | Valor de um campo sint32 ou sint64 lido. |
| `pb_de_sfixo32(v: stone) -> stone` | Valor de um campo sfixed32 lido. |
| `pb_de_double(v: stone) -> crystal` | Valor de um campo double lido. |
| `pb_de_float(v: stone) -> crystal` | Valor de um campo float lido. |
| `pb_de_texto(bytes: Array<stone>) -> PbTexto` | Valor de um campo string lido. ok=false se tiver byte zero, que obsidian nao guarda. |
| `pb_de_inteiros(bytes: Array<stone>) -> Array<stone>` | Inteiros de um campo repeated empacotado. Em bytes invalidos, quake. |

Tipos:

```ofs
monolith PbLeitor { buf: Array<stone>  pos: stone }
monolith PbCampo { ok: bool  fim: bool  erro: obsidian  numero: stone  tipo: stone  v: stone  bytes: Array<stone> }
monolith PbTexto { ok: bool  valor: obsidian }
```

## Limites

- Não lê arquivos `.proto` nem gera código. Não faz gRPC.
- Grupos (tipos 3 e 4, abandonados) são recusados.
- `uint64` acima de 2^63-1 aparece como número negativo, com os mesmos bits.

## Testes

```bash
bash pacotes/protobuf/tests/run.sh
```

## Dependências

Nenhum outro pacote.
