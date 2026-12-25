# Ideias de novas bibliotecas

Lista de bibliotecas que ainda não existem no repositório. Não é compromisso: cada ideia precisa de
pedido, escopo e testes antes de virar pacote (ver `docs/PROCESSO-DE-RELEASE.md`).

Revisada em 2026-12-25. O que já existe está no [catálogo](https://adamgabriel1.github.io/ofs-libs/catalogo/)
e no `README.md`, que é gerado a partir de `pacotes/`; esta página lista só o que falta.

## Prioridade: o que já existe

Com mais de 240 pacotes, quase todos em 0.x, melhorar os atuais vale mais do que criar outros:

1. Testar contra servidores reais: `postgres`, `mysql`, `imap`, `s3`, `oauth2`, `stomp`, `nats`, `llm-cliente` e `mcp` só foram testados contra servidores falsos.
2. Fechar os achados abertos de `docs/ANALISE-PACOTES-2026-12-10.md`.
3. Levar os mais usados a 1.0, com a API congelada. Subir para 1.0 exige versão nova dos dependentes, porque `^0.1.0` não aceita 1.0.0.

## Ideias em aberto

- **Streaming no `https-cliente`**: ler a resposta em partes. Destrava respostas longas no `llm-cliente` com `sse` e downloads grandes.
- **JetStream no `nats`**: entrega garantida. Depende de cabeçalhos no protocolo.
- **TLS no `nats` e no `stomp`**.
- **Argon2**: só se o `scrypt` não bastar; precisa do OpenSSL 3.2 ou mais novo.
- **Recursos e prompts no `mcp`**: quando alguém precisar.

## Como escolher a próxima

1. Ligada a algo que já existe e que o usuário já usa (`sqlcli`, `ofsweb`, `cli`).
2. Pequena o suficiente para caber em um ciclo de teste e release.
3. Sem dependência nova de terceiros (a regra do projeto).
