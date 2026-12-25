# Changelog

## 0.1.2 — 2026-12-25

- Passa a usar `codificacao`, `ofsweb` 1.0.

## 0.1.1 — 2026-12-25

- `ofsweb` declarado em `[deps]`: o código já usava o pacote, mas o Quarry não o instalava junto.
- Segurança: `tls = "exigir"` agora cifra a conexão quando o servidor oferece STARTTLS. Antes, com a oferta presente, a sessão seguia em claro e sem erro.
- `prazo_ms` passa a valer: antes uma resposta que demorasse mais de cerca de 1 s virava erro `conexao`.
- Endereço com espaço, `<`, `>` ou controle é recusado (injeção de parâmetro).
- CR solto na mensagem vira CRLF (SMTP smuggling).

## 0.1.0

- Primeira versão: `smtp_conectar` (saudação, EHLO, STARTTLS com verificação de
  certificado e EHLO de novo), `smtp_autenticar` (LOGIN/PLAIN),
  `smtp_enviar` (MAIL FROM/RCPT TO/DATA com dot-stuffing) e `smtp_encerrar`.
- Regra de segurança: `smtp_autenticar` recusa com `auth_sem_tls` **antes de
  mandar qualquer byte** quando o STARTTLS não foi concluído; endereços,
  credenciais e identidade de EHLO com CR/LF também são recusados antes do fio.
- Testes em `tests/test_smtp_cliente.ofs` (25 checagens) contra servidor falso
  plano (OFS) e servidor com STARTTLS/AUTH (Python), sem internet.
