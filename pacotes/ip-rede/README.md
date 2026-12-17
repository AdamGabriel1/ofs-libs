# ip-rede

Valida e normaliza endereços IPv4 (RFC 791) e IPv6 (RFC 4291), faz parse de
CIDR (RFC 4632) e verifica pertencimento a rede. Em OFS puro, sem
dependências.

## Uso

```ofs
attach {F:caminho/para/ip-rede/lib/ip_rede.ofs}

if (!ipr_validar("2001:db8::1")) { /* ... */ }
forge n: obsidian = ipr_normalizar("2001:0DB8:0:0:0:0:0:1");   // "2001:db8::1"

forge r: IprRede = ipr_parsear_cidr("192.168.0.0/24");
if (r.ok && ipr_contem("192.168.0.0/24", "192.168.0.199")) { /* dentro */ }
if (ipr_mesma_rede("192.168.0.5", "192.168.0.99", 24)) { /* mesma /24 */ }
```

## API

| Função | Entrada | Saída |
|---|---|---|
| `ipr_validar(endereco)` | IPv4 ou IPv6 | `bool` |
| `ipr_normalizar(endereco)` | idem | forma canônica, ou `""` |
| `ipr_parsear_cidr(rede)` | `endereco/prefixo` | `IprRede { ok, erro, familia, bytes, prefixo }` |
| `ipr_contem(rede, endereco)` | CIDR + endereço | `bool` |
| `ipr_mesma_rede(a, b, prefixo)` | 2 endereços + prefixo | `bool` |

## Formas aceitas

- **IPv4**: 4 grupos decimais `0..255`, sem zero à esquerda (`01` recusado —
  ambiguidade octal).
- **IPv6**: grupos hex de 1..4 dígitos, caixa livre; no máximo um `::`
  comprimindo UMA corrida de grupos zero (que pode ser o endereço inteiro,
  `::`); a forma com IPv4 embutido no fim (`::ffff:192.168.0.1`) é aceita e
  vira grupos hex (`::ffff:c0a8:1`).
- **Normalização** (RFC 5952): caixa baixa; a MAIOR corrida de zeros é
  comprimida (a primeira em caso de empate); corrida de um grupo zero NÃO é
  comprimida.
- **CIDR**: `endereco/prefixo` com `0..32` (v4) ou `0..128` (v6), sem zero à
  esquerda no prefixo; endereço sem barra vale prefixo cheio (`1.2.3.4` =
  `1.2.3.4/32`).
- `ipr_contem` e `ipr_mesma_rede` devolvem `false` para entradas inválidas ou
  famílias diferentes (v4 vs v6 nunca se misturam).

## Testes

```
bash pacotes/ip-rede/tests/run.sh
```

84 checagens, conferidas caso a caso contra a referência `ipaddress` do
Python: validação v4/v6 (limites, zeros à esquerda, `::` dobrado, grupos
errados, IPv4 embutido), normalização RFC 5952 (compressão, empate, zero
único, caixa alta, mapped), CIDR (limites de prefixo por família, formatos
errados) e contenção/mesma rede (/0, /24, /28, /32, /64, /96, /128).

## O que não faz

- Não faz DNS, varredura de portas nem nenhuma comunicação de rede.
- Não calcula primeiro/último endereço, broadcast, máscara textual nem
  agregação de rotas.
- Não aceita notação decimada para IPv4 inteiro (`3232235521`) nem zone-id
  (`fe80::1%eth0`).
- IPv4-mapped não vira endereço v4 na saída: é IPv6 normalizado.
- Zeros à esquerda em octeto v4 e prefixo CIDR são **recusados**, não
  reinterpretados.

## Dependências

Nenhuma.

Referências: RFC 791 (IPv4), RFC 4291 (IPv6), RFC 4632 (CIDR), RFC 5952
(normalização).
