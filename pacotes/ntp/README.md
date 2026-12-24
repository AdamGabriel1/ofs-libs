# ntp

Pergunta a hora a um servidor NTP e diz quanto o relógio local está errado.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {ntp}`.

```ofs
attach {F:../lib/ntp.ofs}

core main() {
    forge r: NtpRes = ntp_consulta("a.ntp.br");
    if (r.ok) { echo("o relogio local esta errado em ", 0 - r.desvio_ms, " ms"); }
    else { echo(r.erro); }
}
```

## API

| Função | O que faz |
|---|---|
| `ntp_consulta(servidor: obsidian = "pool.ntp.br", porta: stone = 123, prazo: stone = 3) -> NtpRes` | Consulta um servidor, com `prazo` em segundos. Nao pergunte mais de uma vez por minuto a servidores publicos. |
| `ntp_agora_ms(r: NtpRes) -> stone` | Hora certa em milissegundos desde 1970, somando ao relogio local o desvio de uma consulta. |

Tipos:

```ofs
monolith NtpRes { ok: bool  erro: obsidian  desvio_ms: stone  atraso_ms: stone  estrato: stone }
```

## Limites

- Não acerta o relógio do sistema.
- Uma consulta só: o erro pode chegar à metade do `atraso_ms`.
- Sem autenticação (NTS): não use a hora como prova de segurança.
- Só IPv4.
- Testado contra um servidor falso local.

## Testes

```bash
bash pacotes/ntp/tests/run.sh
```

## Dependências

- `codificacao`
