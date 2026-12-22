# robots

Leitor de `robots.txt` segundo a RFC 9309: escolhe o grupo do agente, aplica a regra mais longa e entende `*` e `$`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {robots}`.

```ofs
attach {F:../lib/robots.ofs}

core main() {
    forge r: Robots = robots_ler("User-agent: *\nDisallow: /admin\nAllow: /admin/ajuda\n");
    echo(robots_permite(r, "MeuBot/1.0", "/admin/usuarios"));   // false
    echo(robots_permite(r, "MeuBot/1.0", "/admin/ajuda"));      // true
}
```

## API

| Função | O que faz |
|---|---|
| `robots_ler(texto: obsidian) -> Robots` | Le um robots.txt. Nunca falha: linhas desconhecidas sao ignoradas, como manda a RFC. |
| `robots_permite(r: Robots, agente: obsidian, caminho: obsidian) -> bool` | O agente pode visitar o caminho (com a query, ex.: "/busca?q=x")? Vale a regra de padrao mais longo; no empate, Allow. "/robots.txt" e sempre permitido. |
| `robots_atraso(r: Robots, agente: obsidian) -> stone` | Crawl-delay em segundos para o agente (extensao comum, fora da RFC), ou -1 se nao houver. Fracoes sao cortadas. |

Tipos:

```ofs
monolith RobotsRegra { permite: bool  padrao: obsidian }
monolith RobotsGrupo { agentes: Array<obsidian>  regras: Array<RobotsRegra>  atraso: stone }
monolith Robots { grupos: Array<RobotsGrupo>  sitemaps: Array<obsidian> }
```

## Limites

- Não baixa o arquivo. A RFC pede para tratar resposta 4xx como "tudo permitido" e 5xx como "tudo proibido"; isso fica com quem baixa.

## Testes

```bash
bash pacotes/robots/tests/run.sh
```

## Dependências

Nenhum outro pacote.
