# s3

Envia, baixa, apaga e lista objetos em armazenamento compatível com S3, com assinatura AWS Signature V4, e gera endereços assinados.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {s3}`.

```ofs
attach {chrono}
attach {F:../lib/s3.ofs}

core main() {
    // em producao, leia a chave e o segredo do ambiente
    forge c: S3Conta = s3_conta("https://meu-bucket.s3.sa-east-1.amazonaws.com", "sa-east-1", "CHAVE", "SEGREDO");
    // forge r: S3Res = s3_envia(c, "relatorios/hoje.csv", "a;b\n1;2\n", "text/csv");
    // if (!r.ok) { echo(r.erro); }

    // endereco que baixa o arquivo sem credenciais durante 10 minutos
    forge u: obsidian = s3_url(c, "GET", "relatorios/hoje.csv", 600, chrono.unix());
    echo(ofs_str_contains(u, "X-Amz-Signature="));    // true
}
```

Precisa do OpenSSL do sistema: `OFS_FFI_LIBS="libssl.so.3:libcrypto.so.3"` no `ofs run`. No `ofs build` a
variável é `OFS_LINK_LIBS="-lssl -lcrypto"`, mas o `ofs` 3.0.11 e o 3.0.27 a ignoram no Linux quando ligam com o
`ld`, e a ligação falha.

## API

| Função | O que faz |
|---|---|
| `s3_conta(endereco: obsidian, regiao: obsidian, chave: obsidian, segredo: obsidian) -> S3Conta` | Conta. Em servicos que nao usam regiao, "us-east-1" ou "auto" costuma servir. |
| `s3_assinatura(c: S3Conta, metodo: obsidian, caminho: obsidian, query: obsidian, cabecalhos: obsidian, assinados: obsidian, hash_corpo: obsidian, instante: obsidian) -> obsidian` | Assinatura V4 em hexadecimal. `cabecalhos` sao as linhas "nome:valor\n" em minusculas e em ordem; `assinados`, os nomes separados por ";". `instante` tem a forma 20130524T000000Z. |
| `s3_envia(c: S3Conta, objeto: obsidian, corpo: obsidian, tipo: obsidian = "text/plain; charset=utf-8") -> S3Res` | Grava um objeto de texto, trocando o que existir com o mesmo nome. |
| `s3_baixa(c: S3Conta, objeto: obsidian) -> S3Res` | Le um objeto de texto. Se nao existir, erro "NoSuchKey". |
| `s3_apaga(c: S3Conta, objeto: obsidian) -> S3Res` | Apaga um objeto. O S3 responde sucesso mesmo se ele nao existir. |
| `s3_lista(c: S3Conta, prefixo: obsidian = "", continua: obsidian = "", max: stone = 100) -> S3Lista` | Lista objetos cujo nome comeca com `prefixo`, em paginas de ate `max` (1 a 1000). `continua` e a `proxima` da pagina anterior. |
| `s3_url(c: S3Conta, metodo: obsidian, objeto: obsidian, segundos: stone, agora: stone) -> obsidian` | Endereco assinado, que qualquer um pode usar ate vencer: "GET" para baixar ou "PUT" para enviar sem conhecer as credenciais. `segundos` de 1 a 604800 (7 dias); `agora` e o relogio em segundos Unix. "" se algo for invalido. |

Tipos:

```ofs
monolith S3Conta { endereco: obsidian  regiao: obsidian  chave: obsidian  segredo: obsidian  token: obsidian  ms: stone  ca: obsidian }
monolith S3Res { ok: bool  erro: obsidian  status: stone  corpo: obsidian }
monolith S3Lista { ok: bool  erro: obsidian  chaves: Array<obsidian>  tamanhos: Array<stone>  proxima: obsidian }
```

## Limites

- Só objetos de texto: byte zero não passa por `obsidian`. Para binários, gere o endereço com `s3_url` e use outro cliente.
- Resposta de até 16 MiB. Sem envio em partes (multipart).
- Nome de objeto com `.` ou `..` entre barras não é tratado à parte.
- As assinaturas conferem com os exemplos da AWS e com um servidor falso; **ainda não foi testado com um serviço de verdade.**

## Testes

```bash
bash pacotes/s3/tests/run.sh
```

## Dependências

Pacotes: `codificacao`, `hmac`, `https-cliente`, `url`, `xml`.
