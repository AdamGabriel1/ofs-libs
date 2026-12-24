# pix

Gera, lê e confere o código "copia e cola" do Pix (BR Code) e desenha o QR Code.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {pix}`.

```ofs
attach {F:../lib/pix.ofs}

core main() {
    forge p: Pix = pix_novo("ana@exemplo.com.br", "Ana Lima", "Recife", 1990);    // R$ 19,90
    p.txid = "PEDIDO42";
    forge r: PixRes = pix_codigo(p);
    if (!r.ok) { echo(r.erro); return; }
    echo(r.codigo);                       // o texto copia e cola
    forge svg: obsidian = pix_svg(r.codigo);    // o QR Code, pronto para uma pagina

    forge lido: Pix = pix_le(r.codigo);
    echo(lido.nome + " " + lido.valor);   // Ana Lima 1990
}
```

## API

| Função | O que faz |
|---|---|
| `pix_novo(chave: obsidian, nome: obsidian, cidade: obsidian, valor: stone = 0) -> Pix` | Cobranca para a chave Pix. Preencha valor, txid e descricao se quiser. Nome (ate 25) e cidade (ate 15) sem acentos. |
| `pix_tipo_chave(c: obsidian) -> obsidian` | Tipo da chave: "cpf", "cnpj", "telefone", "email", "aleatoria" ou "" se nao for uma chave Pix valida. CPF e CNPJ sem pontos; telefone com +55; letras de e-mail e da chave aleatoria em minusculas. |
| `pix_codigo(p: Pix) -> PixRes` | Codigo copia e cola. |
| `pix_svg(codigo: obsidian) -> obsidian` | Desenho do QR Code em SVG. "" se o codigo for vazio ou grande demais para o pacote qrcode. |
| `pix_le(codigo: obsidian) -> Pix` | Le e confere um codigo copia e cola. Em erro, ok=false e `erro` diz o motivo. A chave vem como esta no codigo, sem validar o tipo. |

Tipos:

```ofs
monolith Pix { ok: bool  erro: obsidian  chave: obsidian  url: obsidian  nome: obsidian  cidade: obsidian  valor: stone  txid: obsidian  descricao: obsidian }
monolith PixRes { ok: bool  erro: obsidian  codigo: obsidian }
```

## Limites

- Não fala com o banco: não confirma pagamento nem confere se a chave existe.
- Nome, cidade e descrição sem acentos. O pacote `slug` ou `normalizacao-unicode` ajuda a tirá-los.
- Na cobrança dinâmica, a assinatura do conteúdo apontado pela `url` não é conferida.

## Testes

```bash
bash pacotes/pix/tests/run.sh
```

## Dependências

Pacotes: `crc`, `docs-br`, `qrcode`.
