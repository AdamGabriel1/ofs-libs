# ADR 0001: TLS herdado do https-cliente e recusa de AUTH em texto claro

## Status

Aceito.

## Contexto

O pedido pedia um cliente SMTP com `conectar`/`autenticar`/`enviar`/`encerrar`
e a regra: "sem TLS no OFS, recusar enviar credenciais em texto claro e
registrar". O repositório já tem OpenSSL ligado em runtime pelo `https-cliente`
(`OFS_FFI_LIBS`), então TLS existe no OFS — via binding das funções `SSL_*` — e a
regra fica: credencial só entra no fio dentro de TLS.

## Decisão

- STARTTLS (RFC 3207) com o mesmo arcabouço do `https-cliente`: `SSL_CTX` com
  armazem do sistema + CA extra, `SSL_set1_host` para verificar o nome do host,
  SNI e handshake sobre o fd já conectado. Depois do upgrade o EHLO é refeito
  (as capacidades do texto claro são esquecidas).
- AUTH LOGIN e AUTH PLAIN (RFC 4954), Base64 do pacote `codificacao`. O
  `AUTH PLAIN` monta `\0usuario\0senha` direto em buffer de bytes — o NUL não
  atravessa `obsidian`.
- Sem TLS concluído, `smtp_autenticar` devolve `auth_sem_tls` com `codigo = 0`:
  nada é escrito no fio. O teste correspondente conecta num servidor que
  *oferece* AUTH em claro e confere que nenhum comando saiu (o servidor
  responderia 538 se saísse; a checagem exige `codigo == 0`).
- Endereço, credencial e identidade de EHLO com CR/LF são recusados no cliente
  (injeção de comando SMTP — o `MAIL FROM:<a@b\r\nX>` nunca sai daqui).
- Leitura de linha byte a byte com prazo absoluto por comando (`sock.mono_ms`),
  o desenho do `redis`; o byte lido vai para um rascunho separado, porque
  escrever sobre a linha em construção pisava o primeiro caractere dela.
- Testes com dois servidores falsos: o plano em OFS (o desenho do
  `http-cliente`) e o com STARTTLS/AUTH em Python com certificado autoassinado
  novo por rodada (o desenho do `https-cliente`), mais uma CA estranha para o
  handshake negativo.

## Consequências

- Depender de `codificacao` para o Base64 (a alternativa embutida duplicaria
  código de um pacote registrado). O `mime-tipos` ficou de fora: o SMTP é
  transporte, e o cabeçalho `Content-Type`/MIME da mensagem é do chamador —
  registrado no README.
- Sem SMTPS implícito (465) e sem CRAM-MD5/OAuth2 no 0.1.0 — fora do escopo,
  documentado no "O que não faz".
- O servidor de teste em Python usa `ssl` da stdlib — sem terceiros.
