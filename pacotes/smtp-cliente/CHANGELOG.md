# Changelog

## 0.1.0

- Primeira versão: `smtp_conectar` (saudação, EHLO, STARTTLS com verificação de
  certificado e EHLO de novo), `smtp_autenticar` (LOGIN/PLAIN),
  `smtp_enviar` (MAIL FROM/RCPT TO/DATA com dot-stuffing) e `smtp_encerrar`.
- Regra de segurança: `smtp_autenticar` recusa com `auth_sem_tls` **antes de
  mandar qualquer byte** quando o STARTTLS não foi concluído; endereços,
  credenciais e identidade de EHLO com CR/LF também são recusados antes do fio.
- Testes em `tests/test_smtp_cliente.ofs` (25 checagens) contra servidor falso
  plano (OFS) e servidor com STARTTLS/AUTH (Python), sem internet.
