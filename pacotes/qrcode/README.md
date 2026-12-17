# qrcode

Geração de QR Code (ISO/IEC 18004) para texto UTF-8: modo byte, níveis de
correção L/M/Q/H, versões 1 a 10, escolha automática de versão e de máscara
pela penalidade do ISO. Saídas: matriz de módulos, ASCII e SVG.

Sem dependências de pacotes.

## Uso

```ofs
attach {F:caminho/para/qrcode/lib/qrcode.ofs}

forge op: QrOpcoes;
op.nivel = "M"; op.versao = 0;          // 0 = menor versão que couber
forge q: QrMatriz = qr_gerar("0123456789!", op);

if (q.ok) {
    echo(qr_para_ascii(q));             // "##  " por módulo + quiet zone 4
    echo(qr_para_svg(q));               // <svg ...> com rect por módulo escuro
}
```

`QrOpcoes { nivel: obsidian, versao: stone }` — nível `"L"`/`"M"`/`"Q"`/`"H"`
(vazio = `"L"`), versão 1–10 (0 escolhe a menor que couber). `QrMatriz` traz
`ok`, `erro`, `versao`, `nivel`, `tamanho`, `mascara` e `modulos`
(`Array<Array<stone>>` 0/1).

## API

| Função | Saída |
|---|---|
| `qr_gerar(texto, opcoes)` | `QrMatriz` (com `erro` quando recusa) |
| `qr_validar(matriz)` | `bool` — estrutura intacta |
| `qr_para_ascii(matriz)` | texto com `##` por módulo escuro |
| `qr_para_svg(matriz)` | SVG com um `rect` por módulo escuro |

O texto entra como bytes UTF-8 (modo byte do ISO); acentos contam os bytes, não
os caracteres.

## Testes

```
bash pacotes/qrcode/tests/run.sh
```

67 checagens: GF(256) (vetor clássico `0x53 × 0xCA = 0x8F` com 0x11D), as
**16 matrizes completas** (4 textos × 4 níveis) batendo byte a byte com a
referência gerada pela biblioteca `qrcode` do Python — o que cobre escolha de
versão, bitstream, Reed-Solomon, intercalação, montagem, informação de formato
e **a máscara escolhida** —, validação estrutural (localizadores, tempos,
módulo escuro, coerência das duas cópias do formato), rejeição de
adulteração de localizador, saídas ASCII/SVG (contagem de retângulos =
módulos escuros, quiet zone, viewBox) e erros (nível inválido, versão 11,
texto vazio, dado grande demais para a versão 10-H, dado que não cabe na
versão pedida, mensagem de erro presente).

## O que não faz

- Não decodifica QR: geração apenas (`qr_validar` checa a própria estrutura,
  não lê conteúdo).
- Versões 11–40 e micro QR: fora do escopo 0.1.0 (erro claro ao pedir).
- Só o modo byte: sem modos numérico/alfanumérico/kanji (a diferença prática é
  capacidade menor — o mesmo texto cabe numa versão maior).
- Sem PNG/imagem raster: saídas são matriz, ASCII e SVG (vetorial).
- Sem renderização com logotipo, sem ECC customizada, sem ECI.

## Dependências

Nenhuma de pacote. As tabelas de blocos por versão/nível estão embutidas como
texto no próprio pacote (ISO/IEC 18004); o resto usa só os builtins de arrays
e texto (`ofs_array_*`, `ofs_str_*`).

Decisões: `docs/adr/0001-referencia-e-mascara.md`.
