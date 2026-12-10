# ADR 0001: escopo do pacote static

Status: aceito (0.1.0)

## Contexto

O ofsweb ja serve arquivos de uma pasta (`static_dir`), com regras de caminho, MIME restrito e
limite de 16 MiB. Falta um modulo reutilizavel com Content-Type, ETag e cache, sem acoplamento ao
ofsweb.

## Decisao

1. O pacote devolve uma resposta (`StaticResp`) e nao monta HTTP. Quem escreve a resposta e o chamador.
2. Nao depende do ofsweb. A integracao (trocar `static_file` do ofsweb por este pacote) fica para uma
   mudanca futura no ofsweb, fora deste pacote.
3. ETag = SHA-256 do conteudo. O stdlib nao expoe mtime, entao Last-Modified nao e enviado.
4. `Cache-Control: no-cache`: o cliente revalida pelo ETag. Sem opcao de `max-age` nesta versao.
5. Caminho chega ja decodificado (%XX). `..` em qualquer segmento responde 400; segmento com `.`
   inicial (dotfile) responde 404. Mesmo teto de 16 MiB do ofsweb.
6. Sem opcoes de configuracao. Sem cache em memoria.

## Consequencias

- Arquivos binarios com NUL sao truncados por `fs.read` (string da linguagem). Imagens PNG/JPEG com
  NUL nao sao servidas corretamente ate existir leitura por bytes.
- O arquivo e lido duas vezes por requisicao (uma para o hash, outra para o corpo).
