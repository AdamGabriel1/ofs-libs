# link-codigo

> **FORA DO REGISTRO.** Pacote novo, ainda não publicado: não está no `registry.json` nem tem release. Depende de `compressao` (Apache-2.0).

Codifica um programa-fonte em um fragmento de URL (zlib comprimido, depois base64url sem padding) e
decodifica de volta. Serve para compartilhar exemplos no Ofsplay sem servidor, por exemplo
`https://exemplo.invalid/ofsplay#<fragmento>`.

Composição: `compressao` (zlib), `codificacao` (base64 e helpers de bytes) e `url` (validação do
fragmento vindo do navegador).

## Uso

```ofs
attach {F:lib/link_codigo.ofs}

core main() {
    forge e: LinkCodigo = link_codifica("core main() {\n    echo(\"ola\");\n}\n");
    if (e.ok) {
        // e.valor vai depois de '#' na URL
        forge d: LinkCodigo = link_decodifica(e.valor);
        // d.ok e true, d.valor e igual ao texto original
    }
}
```

## API

| Função | Descrição |
|---|---|
| `link_codifica(fonte: obsidian) -> LinkCodigo` | fonte -> fragmento (sem `#`) |
| `link_decodifica(fragmento: obsidian) -> LinkCodigo` | fragmento (sem `#`) -> fonte |
| `lc_teto_entrada() -> stone` | 2048 bytes de fonte |
| `lc_teto_fragmento() -> stone` | 2000 caracteres de fragmento |

`LinkCodigo` tem `ok: bool`, `erro: stone` e `valor: obsidian`. Em erro, `valor` é vazio.

## Códigos de erro

| Código | Significado |
|---|---|
| 1 | fonte vazia (na codificação) ou saída vazia (na decodificação) |
| 2 | fonte acima de 2048 bytes, ou texto decodificado acima de 2048 bytes |
| 3 | fragmento vazio |
| 4 | caractere fora de `A-Za-z0-9-_` depois do `url_decodifica` (inclui `+`, `/`, `=`, `#` e `%XX` inválido) |
| 5 | base64url inválido (tamanho com resto 1 módulo 4, ou `cod_b64_decode_cap` recusou) |
| 6 | zlib inválido (erro de `zlib.comprimir` ou `zlib.descomprimir`, incluindo Adler-32) |
| 7 | caractere não ASCII ou de controle (fora de `\t \n \r` e 32..126) |
| 8 | fragmento acima de 2000 caracteres (teto de URL) |

## Limites e teto

- **Entrada:** 2048 bytes. Acima disso, erro 2. O teto existe para o fragmento caber no limite de URL.
- **Fragmento:** 2000 caracteres. Texto de código comum comprime para bem menos que isso. Texto aleatório
  de 2048 bytes passa de 2000 caracteres (ex.: erro 8), porque o DEFLATE da `compressao` emite só bloco
  fixo e a base64 aumenta 4/3. Quem gera o link deve tratar o erro 8 mostrando a mensagem ao usuário.
- **Alfabeto:** base64url (RFC 4648 §5), sem `+`, `/` nem `=`. Caracteres que o navegador percent-codifica
  são decodificados antes da checagem; `%2B` vira `+` e é recusado (erro 4).
- **Fonte:** só ASCII imprimível mais `\t`, `\n` e `\r`. Bytes >= 128 (UTF-8 com acento) dão erro 7 na
  codificação e na decodificação. O ofs não monta string a partir de byte bruto nesta versão.
- O `#` não faz parte do fragmento: passe só o que vem depois dele.

## Dependências

- `codificacao` (`attach {codificacao}`): `cod_b64_encode`, `cod_b64_decode_cap`, `cod_put8`, `cod_get8`, `cod_zero`.
- `url` (`attach {F:../../url/lib/url.ofs}`): `url_decodifica`.
- `compressao` (`attach {F:../../compressao/lib/compressao.ofs}`): `zlib.comprimir`, `zlib.descomprimir`, `Saida`, `saida_liberar`.

Os `attach` de `url` e `compressao` são caminhos relativos ao repositório `ofs-libs`. Quando o pacote for
publicado, troque por `attach {url}` e `attach {compressao}`.

## Testes

```sh
bash pacotes/link-codigo/tests/run.sh
```

`tests/test_link_codigo.ofs` (21 checagens, MIN = 21 no `run.sh`) cobre: ida e volta (programa com tab
e quebras, letra única, texto repetido, teto exato de 2048 bytes, CR e tab); fragmento só com base64url
(sem `+ / =`); entrada vazia (erro 1); entrada acima do teto (erro 2); texto aleatório acima do teto do
fragmento (erro 8); acento (erro 7); fragmento vazio (erro 3); `+`, `/`, `=`, caractere inválido, `%2B`
e `%zz` (erro 4); tamanho 1 mod 4 (erro 5); zlib inválido (erro 6); fragmento acima de 2000 caracteres
(erro 8).

## Status

Pacote novo, versão 0.1.0, canal `alpha`, fora do registro. Os testes foram escritos, mas a execução
ainda não foi confirmada neste ambiente (ver o relatório da última rodada).
