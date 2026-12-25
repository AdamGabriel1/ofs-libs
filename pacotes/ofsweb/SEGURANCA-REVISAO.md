# Revisao de seguranca (2026-12-13) — achados sem correcao

Escopo: `lib/ofsweb.ofs`, `lib/ofsweb_sock.ofs` (repositorio `ofsweb/`) e `ofs-libs/pacotes/ofsweb`.
Os itens abaixo tem incerteza sobre explorabilidade ou exigem decisao de design, por isso nao foram corrigidos
(a regra desta revisao: sem mudar comportamento publico).

## Verificado sem achado (repositorio `ofsweb/`)

- Path traversal em estaticos: `path_decode` roda antes de `has_dotdot`, entao `%2e%2e`, `%2f` e `%00` nao escapam de `pub`.
  Segmentos com ponto inicial (dotfiles) sao 404. Extensao fora de `mime_of` e 404.
- Cabecalhos: limite de `hdr_s` (8192) com 431, contagem por buffer fixo `hdr_s + body_s + 1`, NUL cedo com 400.
  `recv_into` le no maximo `cap - off`, sem estouro do buffer.
- Chunked: tamanho em hex com no maximo 12 digitos, linha de tamanho com no maximo 128 bytes, total limitado por `body_s`.
- Sessao: id vem de `random.secure_bytes(16)` (128 bits hex, `/dev/urandom` ou `getrandom`), nao e previsivel.
  Cookie do cliente so serve de chave de busca; nao ha fixacao de sessao.
- Set-Cookie e Content-Type/Allow validam CR/LF e tokens de cookie.

## Decisoes sobre os achados (estado atual do repositorio)

Verificado no codigo em uma segunda passada. Varios itens antigos ja estavam corrigidos
e a lista anterior estava defasada.

1. **Flood de sessoes (despejo).** Resolvido: `session()` nao cria entrada; a entrada so
   entra no store no primeiro `session_set`, com `sid` valido.
2. **Sem expiracao de sessao.** Resolvido: `session_ttl` (padrao 1800 s), renovado a cada gravacao.
3. **Estatico com link simbolico.** Resolvido: `static_file` usa `dentro_da_pasta` (realpath).
   Um link interno que sai de `pub` passa a responder 404.
4. **FIFO em `public/`.** Aceito. Exige escrita em `public/`, que ja implica controle total do conteudo servido.
5. **`r.extra` sem sanitizacao.** Aceito como contrato da API (`"\r\nNome: valor"`). `set_cookie` e
   `clear_cookie` ja validam o que o framework gera. Aplicacao que coloca valor do usuario em `extra`
   precisa validar. Documentado no README.
6. **`Content-Length` duplicado.** Aceito. Sem proxy na frente nao ha dessincronia. Rejeitar duplicados
   mudaria comportamento; fica como recomendacao para quem colocar proxy.
7. **`return;` em funcao `-> stone`.** Resolvido: o repositorio ja usa `return 0`.
8. **Keep-alive sem teto.** Corrigido: 100 pedidos por conexao. O 100o pedido responde
   `Connection: close`. Teste em `tests/test_phase2.sh`.
9. **`cookie()` sem validacao de valor.** Aceito. E so chave de busca. Escapar na saida e
   responsabilidade da aplicacao (o pacote tem `html_esc`).
10. **Divergencia entre as copias de `lib/`.** Resolvido: as copias do repositorio e de
    `ofs-libs/pacotes/ofsweb/lib` sao identicas (verificado com diff).

## Corrigido nesta revisao (somente no pacote)

- `ofs-libs/pacotes/ofsweb/lib/ofsweb.ofs`, `is_dir`: o buffer de 1 byte era alocado e nunca liberado a cada GET de
  caminho estatico. Adicionado `ofs_free(buf)`. Teste de regressao em `tests/test_security.sh` (200 requisicoes a um
  diretorio com nome `pasta.css` -> 404; depois arquivo comum -> 200). O teste nao mede memoria: ele so guarda o caminho alterado.
