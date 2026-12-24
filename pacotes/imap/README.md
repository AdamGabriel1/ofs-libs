# imap

Lê e-mails de um servidor IMAP: pastas, busca, mensagens e marcas de leitura.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {imap}`.

```ofs
attach {F:../lib/imap.ofs}

core main() {
    forge c: Imap = imap_conecta("imap.exemplo.com");
    if (!c.aberta) { quake c.erro; }
    if (!imap_entra(c, "ana@exemplo.com", "senha-de-aplicativo")) { quake c.erro; }
    echo(imap_abre(c, "INBOX"), " mensagens");
    cycle (uid in imap_busca(c, "UNSEEN")) {
        echo(imap_cabecalhos(c, uid));    // ou eml_le(imap_mensagem(c, uid)), com o pacote eml
    }
    imap_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `imap_conecta(host: obsidian, porta: stone = 993, cifrada: bool = true, prazo: stone = 30) -> Imap` | Conecta. Com `cifrada` = true usa TLS desde o inicio e confere o certificado. Confira c.aberta. |
| `imap_entra(c: Imap, usuario: obsidian, senha: obsidian, permite_claro: bool = false) -> bool` | Entra com usuario e senha. Sem TLS a senha passaria aberta pela rede: a entrada e recusada, a menos que `permite_claro` seja true. Gmail e Outlook pedem uma senha de aplicativo ou OAuth; a senha normal nao funciona. |
| `imap_codifica_pasta(s: obsidian) -> obsidian` | Nome de pasta com acento no UTF-7 modificado do IMAP (RFC 3501, 5.1.3): "Lixo é" vira "Lixo &AOk-". |
| `imap_decodifica_pasta(s: obsidian) -> obsidian` | O inverso de imap_codifica_pasta. |
| `imap_pastas(c: Imap) -> Array<obsidian>` | Nomes das pastas, com acentos. Lista vazia com c.erro preenchido se falhar. |
| `imap_abre(c: Imap, pasta: obsidian, altera: bool = false) -> stone` | Abre uma pasta e devolve quantas mensagens ela tem, ou -1. Por padrao so para leitura; com `altera`, imap_marca funciona. A caixa de entrada e "INBOX". |
| `imap_busca(c: Imap, criterio: obsidian = "UNSEEN") -> Array<stone>` | UIDs das mensagens que atendem ao criterio do IMAP: "ALL", "UNSEEN", "SINCE 5-Mar-2024", "FROM ana LARGER 100000". So ASCII; para texto livre ou com acento, use imap_busca_texto. Lista vazia pode ser falha: olhe c.erro. |
| `imap_busca_texto(c: Imap, campo: obsidian, texto: obsidian) -> Array<stone>` | UIDs das mensagens com `texto` no campo: "SUBJECT", "FROM", "TO", "BODY" ou "TEXT" (tudo). |
| `imap_mensagem(c: Imap, uid: stone) -> obsidian` | Mensagem inteira, pronta para eml_le. Nao marca como lida. "" se falhar. |
| `imap_cabecalhos(c: Imap, uid: stone) -> obsidian` | So os cabecalhos (de, assunto, data): bem mais rapido para montar uma lista. |
| `imap_marca(c: Imap, uid: stone, marca: obsidian, liga: bool = true) -> bool` | Liga ou desliga uma marca: "\\Seen" (lida), "\\Flagged" (com estrela), "\\Answered", "\\Deleted". A pasta precisa ter sido aberta com altera = true. |
| `imap_fecha(c: Imap) -> void` | Encerra. |

Tipos:

```ofs
monolith Imap { fd: stone  ssl: *stone  aberta: bool  erro: obsidian  buf: *stone  i: stone  n: stone  seq: stone  claro: bool  linhas: Array<obsidian>  textos: Array<obsidian> }
```

## Limites

- Só entrada com usuário e senha; sem OAuth 2 (XOAUTH2), que contas corporativas do Google e da Microsoft exigem.
- TLS desde o início (porta 993); sem STARTTLS.
- Não move, apaga de vez nem grava mensagens, e não espera novidades (IDLE).
- Mensagens de até 64 MB, inteiras na memória. Bytes 0 são descartados.
- O exemplo usa um servidor fictício. Testado contra um servidor falso, com e sem TLS, não contra um servidor real.

## Testes

```bash
bash pacotes/imap/tests/run.sh
```

## Dependências

Nenhum outro pacote.
