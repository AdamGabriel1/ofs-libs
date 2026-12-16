# cors

Calcula os cabecalhos CORS de uma resposta HTTP, dada a politica do chamador. Funcao pura: nao e middleware e nao escreve o socket. O chamador (por exemplo o ofsweb) acrescenta os cabecalhos devolvidos.

- Código: `lib/`. Entrada: `lib/cors.ofs`.
- Testes: `bash pacotes/cors/tests/run.sh`.
- Estado: beta, nao publicado no registro.

## Uso

```ofs
attach {F:lib/cors.ofs}

forge p: CorsPolitica;
p.origens = "https://app.exemplo, https://adm.exemplo";
p.metodos = "GET, POST";
p.cabecalhos = "Content-Type, Authorization";
p.credenciais = false;
p.idade = 600;

forge r: CorsResp = cors_resolve(p, metodo_do_pedido, origem_do_pedido, metodo_pedido, cabecalhos_pedido);
// r.erro: "" ou a mensagem de politica invalida (nao acrescente cabecalhos nesse caso)
// r.preflight: metodo do pedido e OPTIONS
// r.permitido: origem, metodo e cabecalhos passaram
// r.cabecalhos: linhas "Nome: valor" para acrescentar a resposta
```

- `metodo`: metodo HTTP do pedido. Em OPTIONS (pre-voo), o metodo testado e `metodo_pedido` (valor de `Access-Control-Request-Method`), e os cabecalhos testados vem de `cabecalhos_pedido` (valor de `Access-Control-Request-Headers`). Passe `""` quando o pedido nao tiver o cabecalho.
- `origem`: valor de `Origin`. `""` (ausente) nunca e permitida.
- Listas da politica (`origens`, `metodos`, `cabecalhos`) sao textos separados por virgula. `origens = "*"` aceita qualquer origem, mas nao pode ser usada com `credenciais = true`.

## Cabecalhos devolvidos

- Sempre: `Vary: Origin`.
- Quando permitido: `Access-Control-Allow-Origin: <origem do pedido>` (a origem e ecoada, nunca `*`).
- Com `credenciais`: `Access-Control-Allow-Credentials: true`.
- Pre-voo permitido: `Access-Control-Allow-Methods`, `Access-Control-Allow-Headers` (da politica) e `Access-Control-Max-Age` quando `idade > 0`.

Origem fora da lista, metodo fora da lista ou cabecalho pedido fora da lista: nenhum `Access-Control-Allow-Origin` sai, so `Vary: Origin`.

## Regras

- Metodo e origem sao comparados exatos (case-sensitive). Nomes de cabecalho pedidos sao comparados sem caixa.
- Politica com `*` e `credenciais = true` devolve `erro` e nenhum cabecalho.

## Limites conhecidos

- `shortcut: origem e metodo comparados exatos, sem normalizar caixa do host; upgrade se a app receber origens em caixa mista.`
- `shortcut: sem Access-Control-Expose-Headers, Timing-Allow-Origin nem Private Network Access; upgrade se a app precisar.`
- Nao define o status da resposta de pre-voo (o chamador escolhe, por exemplo 204).
- Listas em busca linear: adequado a poucas origens.

## Licença

Apache-2.0 (ver `LICENSE`).
