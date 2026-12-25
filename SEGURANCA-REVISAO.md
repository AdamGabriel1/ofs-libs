# Revisao de seguranca - pacotes de rede, arquivos e entrada externa

Escopo: redis, websocket, compressao, http-cliente, ofsweb, msgpack, tar, multipart, sqlite/sqlcli/migra, jwt, url.
Itens corrigidos neste ciclo: ver `ofsweb/tests/test_site.sh` (guarda de porta) e `ofsweb/tests/test_site_porta.sh`.

## Incertos (nao corrigidos)

1. **msgpack - contagem de ARR/MAP sem limite** (`msgpack/lib/msgpack.ofs`, `leia`):
   o cabecalho de array/map aceita contagem de ate 2^32-1 (ou 2^16-1 nos formatos menores) sem checar contra os bytes restantes.
   O leitor nao pre-aloca, entao o risco depende do consumidor, que nao foi revisado. Verificar onde `Item.n` vira alocacao.

2. **tar - caminhos com letra de unidade ou UNC** (`tar/lib/tar.ofs`, `caminho_seguro`):
   rejeita `..`, `/` e `\` iniciais, mas nao trata `C:` nem `\\servidor`. O proprio codigo declara isso como shortcut.
   Relevante apenas se o extrator rodar no Windows.

3. **Portas fixas nos testes de redis e websocket** (`redis/tests/run.sh`, `websocket/tests/run.sh`):
   19601, 19650 (teste de recusa, assume porta livre) e 19101-19602 sao fixas. Nao ha colisao entre pacotes.
   Se outro processo ocupar a porta, o teste falha de forma explicita (listen retorna -1 ou a suite acusa FAIL), sem falso positivo.
   Nao corrigido: aceitavel para uma suite local; trocar por porta aleatoria se a suite passar a rodar em paralelo.

## Lido em parte (sem achado confirmado)

- websocket: `ws_frame.ofs` (limite de tamanho, bit de sinal de 64 bits, mascara) lido; `ws_server.ofs` (handshake) nao lido.
- compressao: `inflate.ofs` tem limite de distancia (`dist > saida_len`) e teto de saida; codigo de Huffman e tabelas nao auditados linha a linha.
- multipart: limites `max_cabecalho` (8192), `max_parte` e `max_total` presentes; corpo do parser nao auditado linha a linha.
- url, json, yaml, csv, ini, toml: nao revisados em profundidade.

## Verificado sem achado

- sqlite/sqlcli/migra: SQL com parametros ligados (`bind_text`); migra so concatena inteiro.
- http-cliente: CR/LF recusado em URL (`url`) e em cabecalhos (`pedido`); Content-Length do chamador recusado.
- redis: comandos em RESP com comprimento explicito; limites de bulk, itens, profundidade e total.
- jwt: exige `alg` HS256 e compara assinatura.
- ofsweb: testes de seguranca usam portas aleatorias (20000-40000).

## Revisão de 2026-12-25

Escopo: leitura completa de `lib/` de mysql, postgres, imap, dns, smtp-cliente, paseto e oauth2. Os testes usam servidores
falsos; nenhum foi exercitado contra um servidor real.

Corrigidos, com teste de regressão, salvo indicação:

| Pacote | Problema | Versão |
|---|---|---|
| smtp-cliente | **Grave.** `tls = "exigir"` não negociava TLS quando o servidor oferecia STARTTLS, e a mensagem seguia em claro. O AUTH continuava recusado sem TLS, então a senha não vazava | 0.1.1 |
| smtp-cliente | endereço com `>` ou espaço injetava parâmetros em MAIL e RCPT; CR solto passava na mensagem (SMTP smuggling); resposta acima de 1 s virava erro | 0.1.1 |
| jwt | token vencido aceito se o JSON tivesse espaço antes do `:` de `exp`. Exige token assinado com o segredo certo | 0.1.1 |
| dns | prazo ignorado no UDP | 0.1.2 |
| postgres, ofsweb | escrita em conexão caída podia encerrar o processo com `SIGPIPE` (sem teste próprio: não reproduzido em `ofs run`) | 0.1.1 |

Sem achado grave: mysql, imap, paseto e oauth2. O `oauth2` não confere a assinatura do `id_token` (documentado); para isso
existe o pacote `jwks`.
