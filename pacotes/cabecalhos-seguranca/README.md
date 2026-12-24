# cabecalhos-seguranca

Monta os cabeçalhos que mandam o navegador proteger a página: CSP, HSTS, `nosniff` e outros, com padrões fechados.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {cabecalhos_seguranca}`.

```ofs
attach {F:../lib/cabecalhos_seguranca.ofs}

core main() {
    forge c: Csp = csp_nova();
    csp_permite(c, "img-src", "https://imagens.exemplo.com");
    csp_permite_nonce(c, csp_nonce());
    cycle (h in seg_cabecalhos(c)) { echo(h); }
    echo(seg_hsts(30));
}
```

## API

| Função | O que faz |
|---|---|
| `csp_nova() -> Csp` | Politica fechada: so o proprio site, sem plugins, sem scripts embutidos e sem ser posta em iframe. Abra o que precisar com csp_permite. |
| `csp_permite(c: Csp, diretiva: obsidian, fonte: obsidian) -> void` | Acrescenta uma origem a uma diretiva: csp_permite(c, "img-src", "https://cdn.exemplo.com"). Palavras-chave levam aspas simples: "'self'". Uma diretiva nova comeca com 'self', para nao perder o que default-src ja permitia. Espaco, virgula ou ponto e virgula na origem e erro de programa: mudariam a politica. |
| `csp_nonce() -> obsidian` | Nonce novo de 128 bits. Gere um por resposta e ponha o mesmo em <script nonce="...">. |
| `csp_permite_nonce(c: Csp, nonce: obsidian) -> void` | Permite os scripts da pagina que tiverem o atributo nonce com este valor. |
| `csp_cabecalho(c: Csp, so_relata: bool = false) -> obsidian` | O cabecalho. Com `so_relata` = true, o navegador avisa no console o que bloquearia, sem bloquear: use para testar uma politica nova. |
| `seg_hsts(dias: stone = 365, subdominios: bool = false) -> obsidian` | HSTS: por `dias` o navegador so acessa o site por HTTPS. Comece com poucos dias; nao ha como desfazer antes do prazo em quem ja recebeu. `subdominios` estende a todos os subdominios: confira se todos tem HTTPS. |
| `seg_cabecalhos(c: Csp) -> Array<obsidian>` | Conjunto recomendado para uma resposta: a politica `c` e os cabecalhos fixos. HSTS fica de fora, porque so vale em HTTPS: junte com seg_hsts. |

Tipos:

```ofs
monolith Csp { diretivas: Array<obsidian>  fontes: Array<obsidian> }
```

## Limites

- Os cabeçalhos são uma segunda camada: não substituem o escape do HTML.
- Não confere se o nome da diretiva existe. Teste com `csp_cabecalho(c, true)`.
- `Cross-Origin-Resource-Policy: same-origin` impede outros sites de usar suas imagens: tire se for uma CDN.

## Testes

```bash
bash pacotes/cabecalhos-seguranca/tests/run.sh
```

## Dependências

Nenhum outro pacote.
