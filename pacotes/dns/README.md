# dns

Consulta registros DNS que o sistema não expõe, como MX, TXT e SRV, com repetição e TCP para respostas grandes.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {dns}`.

```ofs
attach {F:../lib/dns.ofs}

core main() {
    forge r: DnsRes = dns_consulta("exemplo.com", "MX");
    if (!r.ok) { echo(r.erro); }
    forge i: stone = 0;
    while (i < ofs_array_len(r.registros)) {
        forge g: DnsRegistro = r.registros[i];
        echo(g.prioridade, " ", g.valor);
        i = i + 1;
    }
}
```

## API

| Função | O que faz |
|---|---|
| `dns_servidor_do_sistema() -> obsidian` | Primeiro servidor IPv4 de /etc/resolv.conf; "" se nao houver. |
| `dns_consulta(nome: obsidian, tipo: obsidian, servidor: obsidian = "", porta: stone = 53, prazo: stone = 3) -> DnsRes` | Consulta `nome` com o tipo "A", "AAAA", "CNAME", "MX", "TXT", "NS", "PTR" ou "SRV". `servidor` e um IPv4; "" usa o do sistema. Tenta 2 vezes, com `prazo` segundos cada. ok com lista vazia quer dizer que o nome existe, mas sem esse tipo. Consulta A pode trazer tambem os CNAME do caminho: olhe o tipo de cada registro. |
| `dns_reverso(ip: obsidian) -> obsidian` | Nome para a consulta PTR de um IPv4: "8.8.4.4" vira "4.4.8.8.in-addr.arpa". "" se nao for um IPv4. |

Tipos:

```ofs
monolith DnsRegistro { nome: obsidian  tipo: obsidian  ttl: stone  valor: obsidian  prioridade: stone  peso: stone  porta: stone }
monolith DnsRes { ok: bool  erro: obsidian  codigo: stone  registros: Array<DnsRegistro> }
```

## Limites

- Servidor só por IPv4.
- Sem DNSSEC, EDNS ou cache: o `ttl` vem no registro para você guardar.
- Nomes com acento precisam estar em punycode.
- Só o primeiro servidor de `/etc/resolv.conf` é usado, sem a lista `search`.
- Testado contra um servidor falso local.

## Testes

```bash
bash pacotes/dns/tests/run.sh
```

## Dependências

- `codificacao`
