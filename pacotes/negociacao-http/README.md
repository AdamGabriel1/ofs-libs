# negociacao-http

Interpreta os cabeçalhos `Accept`, `Accept-Language` e `Accept-Encoding`
(RFC 9110, seções 12.5.1, 12.5.3 e 12.5.4) com pesos `q`. Sem dependências.

## Uso

```ofs
attach {F:caminho/para/negociacao-http/lib/negociacao_http.ofs}

forge a: obsidian = "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8";
if (neg_aceita(a, "application/json")) { /* * * /  casa */ }
forge melhor: obsidian = neg_melhor_tipo(a, ["text/html", "application/json"]);

forge lang: obsidian = "fr-CH, fr;q=0.9, en;q=0.8, de;q=0.7, *;q=0.5";
forge idioma: obsidian = neg_melhor_idioma(lang, ["en", "de", "fr"]);   // "fr"

forge enc: obsidian = "gzip;q=0.5, br;q=0.8";
forge cod: obsidian = neg_melhor_codificacao(enc, ["gzip", "br"]);      // "br"
```

## API

| Família | Funções |
|---|---|
| `Accept` | `neg_aceita(header, tipo)`, `neg_melhor_tipo(header, disponiveis)`, `neg_qualidade(header, tipo)` |
| `Accept-Language` | `neg_aceita_idioma(header, tag)`, `neg_melhor_idioma(header, tags)`, `neg_qualidade_idioma(header, tag)` |
| `Accept-Encoding` | `neg_aceita_codificacao(header, coding)`, `neg_melhor_codificacao(header, codings)`, `neg_qualidade_codificacao(header, coding)` |

A proposta original era `aceita`/`qualidade` genéricos; como as regras de
casamento **diferem por família** (abaixo), cada família ganhou os seus — o
generico `neg_aceita`/`neg_qualidade` cobre `Accept`.

## Regras de casamento

- **Accept**: o range **mais específico** manda — `a/b` > `a/*` > `*/*`.
  `q=0` rejeita; `q` ausente vale 1. O exemplo do RFC (`text/*;q=0.3,
  text/html;q=0.7, */*;q=0.5`) dá `text/plain` q 0.3 e `text/html` q 0.7.
- **Accept-Language**: o **primeiro range na ordem do header** que casa
  (exato ou prefixo com hífen: `en` casa `en-US`, como o *basic filtering*
  do RFC 4647) aplica o seu `q`; `*` casa com o que sobrou.
- **Accept-Encoding**: casamento exato > `*`; o coding `identity` é
  aceitável por padrão quando não listado (RFC 9110 12.5.3).
- Header vazio (string vazia) conta como **sem header**: tudo aceitável
  com q=1.
- `neg_melhor_*`: maior `q` vence; empate — mais específico (tipos) e depois
  a ordem da lista de disponíveis.

## Testes

```
bash pacotes/negociacao-http/tests/run.sh
```

56 checagens: exemplos do RFC 9110/2616 (especificidade, `*/*`, prefixo de
idioma, `*` de fallback), `q=0` rejeitando, `identity` por padrão e recusado
por `identity;q=0`, q com 1–3 decimais, q malformado (letra, `1.5`, `12`,
`0.1234`) caindo no padrão, entradas vazias puladas e header vazio aceitando
tudo.

## O que não faz

- Não altera respostas nem implementa middleware: só a matemática do
  cabeçalho (o `ofsweb`/`static` da vida real chamam isto).
- Sem suporte a parâmetros de range (`level=1` em `text/html;level=1`):
  o parâmetro é ignorado na leitura do `q`.
- Sem `Accept-Charset` (obsoleto) nem `Prefer`/`Want-Representation`.
- Sem variante por servidor (`Vary`), ` Accept-Encoding` de linha de resposta.
- `q` é lido com até 3 decimais (o limite da sintaxe HTTP).

## Dependências

Nenhuma.

Referência: RFC 9110 (seções 12.5.1, 12.5.3, 12.5.4) e RFC 4647 (basic
filtering) — os `q` ficam em milésimos internamente, sem ponto flutuante.
