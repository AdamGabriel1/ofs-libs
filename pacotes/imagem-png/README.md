# imagem-png

Lê e escreve imagens PNG sobre os pacotes `compressao` e `crc`. Na leitura aceita todos os tipos de cor, de 1 a 16 bits, transparência e entrelaçamento Adam7. Na escrita escolhe o menor formato de 8 bits sem perda.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {imagem_png}`.

```ofs
attach {F:../lib/imagem_png.ofs}

attach {fs}

core main() {
    forge i: PngImagem = png_nova(16, 16, png_cor(255, 255, 255));
    forge k: stone = 0;
    while (k < 16) { png_poe(i, k, k, png_cor(200, 0, 0)); k = k + 1; }
    forge pasta: obsidian = fs.temp_dir("png");
    forge erro: obsidian = png_grava(i, fs.join(pasta, "x.png"));
    if (erro != "") { echo(erro); return; }
    forge lida: PngImagem = png_abre(fs.join(pasta, "x.png"));
    fs.remove_all(pasta);
    echo("" + lida.largura + "x" + lida.altura);          // 16x16
    echo(png_pega(lida, 3, 3) == png_cor(200, 0, 0));      // true
}
```

## API

| Função | O que faz |
|---|---|
| `png_cor(r: stone, g: stone, b: stone, a: stone = 255) -> stone` | Pixel a partir dos canais (0 a 255; so os 8 bits baixos contam). |
| `png_nova(largura: stone, altura: stone, cor: stone) -> PngImagem` | Imagem nova preenchida com uma cor. ok=false com medida menor que 1 ou mais de 40 milhoes de pixels. |
| `png_pega(i: PngImagem, x: stone, y: stone) -> stone` | Pixel em (x, y), ou 0 (transparente) fora da imagem. |
| `png_poe(i: PngImagem, x: stone, y: stone, cor: stone) -> void` | Troca o pixel em (x, y). Fora da imagem nao faz nada. |
| `png_ler(b: Array<stone>, max_pixels: stone = 40000000) -> PngImagem` | Le uma imagem PNG a partir dos bytes. Confere CRC, ordem e tamanho dos blocos; bloco critico desconhecido e erro. `max_pixels` limita a imagem aceita. |
| `png_escreve(i: PngImagem) -> PngBytes` | Codifica em PNG. Escolhe sozinho o menor formato de 8 bits sem perda: cinza, RGB ou RGBA. |
| `png_abre(caminho: obsidian, max_pixels: stone = 40000000) -> PngImagem` | Le um arquivo PNG. |
| `png_grava(i: PngImagem, caminho: obsidian) -> obsidian` | Grava em arquivo PNG. Devolve "" ou a mensagem de erro. |

Tipos:

```ofs
monolith PngImagem { ok: bool  erro: obsidian  largura: stone  altura: stone  pixels: Array<stone> }
monolith PngBytes { ok: bool  erro: obsidian  bytes: Array<stone> }
monolith _PngInfo { larg: stone  alt: stone  prof: stone  cor: stone  canais: stone  paleta: Array<stone>  tr: Array<stone> }
```

## Notas

- Os testes comparam os pixels com os lidos pelo Pillow, em imagens com os cinco filtros.

## Limites

- Canais de 16 bits são reduzidos a 8. Gama, perfis de cor (`gAMA`, `iCCP`) e textos são ignorados; PNG animado mostra só a imagem principal.
- A imagem inteira fica na memória, com 8 bytes por pixel. Para arquivos de terceiros, baixe `max_pixels`. O limite vale para as medidas declaradas, não para o tamanho descomprimido.
- No interpretador é lento para fotos grandes. Prefira o programa compilado.

## Testes

```bash
bash pacotes/imagem-png/tests/run.sh
```

## Dependências

Pacotes: `compressao`, `crc`.
