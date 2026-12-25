# smtp-cliente

Cliente SMTP (RFC 5321) com STARTTLS (RFC 3207) sobre o OpenSSL do sistema e
autenticação AUTH LOGIN/PLAIN (RFC 4954). Envio de mensagem inteira
(`MAIL FROM`/`RCPT TO`/`DATA` com dot-stuffing).

**Credenciais só dentro de TLS**: sem STARTTLS concluído, `smtp_autenticar`
recusa com o erro `auth_sem_tls` **antes de mandar qualquer byte** — mesmo que
o servidor ofereça `AUTH` em texto claro.

## Uso

```ofs
attach {F:caminho/para/smtp-cliente/lib/smtp_cliente.ofs}

forge op: SmtpOpcoes;
op.prazo_ms = 10000;   // prazo por comando (padrao 10 s)
op.tls = "exigir";     // "sim" (cifra se o servidor oferecer), "exigir" (sem TLS, nao conecta) ou "nao"
op.ca_arquivo = "";    // PEM de CA extra; vazio = armazem do sistema
op.dominio = "ofs.local"; // identidade do EHLO

forge c: SmtpConexao = smtp_conectar("smtp.exemplo.com", 587, op);
forge r: SmtpResposta = smtp_autenticar(c, "usuario@exemplo.com", "senha", "LOGIN");
forge para: Array<obsidian> = ["destino@exemplo.com"];
forge msg: obsidian = "De: usuario@exemplo.com\r\nAssunto: oia\r\n\r\ncorpo da mensagem\r\n";
forge env: SmtpResposta = smtp_enviar(c, "usuario@exemplo.com", para, msg);
smtp_encerrar(c);
```

## API

| Função | Saída |
|---|---|
| `smtp_conectar(host, porta, opcoes)` | `SmtpConexao` (erro em `.erro`) |
| `smtp_autenticar(conexao, usuario, senha, mecanismo)` | `SmtpResposta` (`"LOGIN"`/`"PLAIN"`; vazio = LOGIN) |
| `smtp_enviar(conexao, de, destinatarios, mensagem)` | `SmtpResposta` |
| `smtp_encerrar(conexao)` | `SmtpResposta` (QUIT) |

`SmtpResposta` traz `ok` (código 2xx/3xx), `codigo`, `texto` (última linha),
`erro` e `linhas` (as linhas da resposta multi-linha). Erros recorrentes:
`conexao`, `prazo`, `saudacao`, `ehlo`, `tls_exigido`, `tls_indisponivel`,
`tls_ca`, `tls_handshake`, `auth_sem_tls`, `endereco_invalido`,
`remetente_recusado`, `destinatario_recusado`, `data`, `mensagem_grande`.

O TLS segue o padrão do `https-cliente`: OpenSSL do sistema resolvido em
runtime (`OFS_FFI_LIBS=libssl.so.3:libcrypto.so.3`), verificação de cadeia com
o armazem do sistema mais o `ca_arquivo` opcional, verificação do nome do host
(`SSL_set1_host`) e SNI. Depois do STARTTLS o EHLO é refeito (RFC 3207).

A mensagem é texto completo (cabeçalhos + corpo): LF ou CR solto vira CRLF e o
dot-stuffing do RFC 5321 §4.5.2 é aplicado (linha que começa com `.` ganha
outro `.`). Limite de 1 MiB.

Endereços com espaço, `<`, `>` ou caractere de controle são recusados antes de qualquer comando (injeção de
comando SMTP); idem para a identidade do EHLO e credenciais com CR/LF.

## Testes

```
bash pacotes/smtp-cliente/tests/run.sh
```

29 checagens, sem internet: um servidor SMTP falso em OFS (plano —
`tests/servidor_falso.ofs`) e um servidor com STARTTLS/AUTH em Python
(`tests/servidor_smtp_tls.py`, certificado autoassinado novo a cada rodada;
uma segunda CA estranha serve o teste negativo de handshake). Cobertura:
saudação 220 e recusa 554, EHLO recusado, prazo vencido, conexão recusada,
**AUTH sem TLS recusado sem mandar comando** (`auth_sem_tls`), política
`exigir` sem oferta recusada, `tls=nao` plano, envio com contagem de bytes
do dot-stuffing, remetente/destinatário recusados (550), injeção de CR/LF
recusada, STARTTLS + EHLO de novo, AUTH LOGIN certo/errado (235/535),
AUTH PLAIN, envio sobre TLS, QUIT (221) e CA estranha recusando o handshake.

## O que não faz

- Sem SMTPS implícito (porta 465): só STARTTLS explícito (RFC 3207) — quem
  precisar de 465 conversa com o mantenedor.
- Sem anexos/MIME multipart: a mensagem é texto; o `Content-Type` e a
  montagem MIME são do chamador (anexo é candidato a versão futura).
- Sem CRAM-MD5, OAuth2/XOAUTH2, sem `SMTPUTF8`, sem pipeline de comandos,
  sem fila de reenvio, sem BCC implícito (todos os destinatários vão no
  `RCPT TO` que o chamador passar).
- Uma mensagem por vez: `smtp_enviar` não reusa transação sem `RSET`.
- Sem timeouts de envio fino (SO_SNDTIMEO): o prazo do 0.1.0 cobre leitura;
  envio em rede local não trava. Registrado como melhoria futura.

## Dependências

Pacote `codificacao` (registro, `^0.2.0`) para o Base64 do AUTH — a mesma
função que `hmac`, `senha` e `totp` usam. Pacote `ofsweb` (registro, `^0.1.1`)
para leitura, escrita e prazo do socket. Da stdlib, só `net` (conexão TCP).

Decisões: `docs/adr/0001-tls-e-recusa-de-auth-em-claro.md`.
