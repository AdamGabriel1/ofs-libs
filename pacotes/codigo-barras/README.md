# codigo-barras

Gera códigos de barras EAN-13, EAN-8, Code 128 e ITF (o do boleto) em SVG ou como imagem PNG.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {codigo_barras}`.

```ofs
attach {F:../lib/codigo_barras.ofs}

core main() {
    forge c: CodigoBarras = cb_ean13("789123456789");
    if (!c.ok) { echo(c.erro); return; }
    echo(c.texto);                       // 7891234567895
    forge svg: obsidian = cb_svg(c);     // pronto para uma pagina
    echo(ofs_str_len(svg) > 0);          // true
    // png_grava(cb_imagem(c), "produto.png");
}
```

## API

| Função | O que faz |
|---|---|
| `cb_ean_dv(d: obsidian) -> stone` | Digito verificador de EAN e UPC para os digitos sem ele; -1 se houver algo que nao seja digito. |
| `cb_ean13(d: obsidian) -> CodigoBarras` | EAN-13 com 12 digitos (calcula o verificador) ou 13 (confere). UPC-A de 12 digitos: ponha um 0 na frente. |
| `cb_ean8(d: obsidian) -> CodigoBarras` | EAN-8 com 7 digitos (calcula o verificador) ou 8 (confere). |
| `cb_itf(d: obsidian) -> CodigoBarras` | ITF: quantidade par de digitos, barra larga com 3 modulos. E o codigo de 44 digitos do boleto. Nao acrescenta digito verificador. |
| `cb_code128(s: obsidian) -> CodigoBarras` | Code 128 para texto ASCII de 32 a 126. Sequencias longas de digitos usam o conjunto C, que ocupa metade do espaco. |
| `cb_svg(c: CodigoBarras, modulo: stone = 2, altura: stone = 80, com_texto: bool = true) -> obsidian` | SVG com `modulo` pixels por modulo, margem de 11 modulos e, se `com_texto`, o texto embaixo. "" se o codigo nao for valido. |
| `cb_imagem(c: CodigoBarras, modulo: stone = 2, altura: stone = 80) -> PngImagem` | Imagem em preto e branco, sem texto, pronta para png_grava. ok=false se o codigo nao for valido. |

Tipos:

```ofs
monolith CodigoBarras { ok: bool  erro: obsidian  tipo: obsidian  texto: obsidian  modulos: obsidian }
```

## Limites

- Só gera, não lê imagens.
- Code 128 aceita ASCII de 32 a 126, sem caracteres de controle nem GS1-128 (FNC1).
- Para imprimir boleto, siga as medidas da Febraban: 103 mm de largura por 13 mm de altura.

## Testes

```bash
bash pacotes/codigo-barras/tests/run.sh
```

## Dependências

Pacotes: `imagem-png`.
