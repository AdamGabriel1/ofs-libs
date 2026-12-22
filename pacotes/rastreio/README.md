# rastreio

Lê e escreve os cabeçalhos `traceparent` e `tracestate` do W3C Trace Context, para ligar os registros de um pedido que passa por vários serviços.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {rastreio}`.

```ofs
attach {F:../lib/rastreio.ofs}

core main() {
    // ao receber um pedido
    forge veio: Rastreio = rastreio_ler("00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01");
    // ao chamar outro servico: mesmo trace, span novo
    forge vai: Rastreio = rastreio_filho(veio);
    echo(vai.trace == veio.trace);                       // true
    echo(ofs_str_len(rastreio_cabecalho(vai)));          // 55
}
```

## API

| Função | O que faz |
|---|---|
| `rastreio_novo(amostrado: bool = true) -> Rastreio` | Comeca um rastreio novo, com trace e span aleatorios. |
| `rastreio_ler(cab: obsidian) -> Rastreio` | Le um cabecalho traceparent. ok=false se for invalido (nesse caso comece um rastreio novo). Versoes futuras sao aceitas pelo prefixo conhecido. |
| `rastreio_filho(pai: Rastreio) -> Rastreio` | Passo filho: mesmo trace, span novo. Use ao chamar outro servico. A partir de um rastreio invalido, comeca um novo. |
| `rastreio_cabecalho(r: Rastreio) -> obsidian` | Valor do cabecalho traceparent. Vazio se o rastreio for invalido. |
| `rastreio_estado(estado: obsidian, chave: obsidian) -> obsidian` | Valor de uma chave no cabecalho tracestate ("a=1,b=2"), ou "". |
| `rastreio_estado_poe(estado: obsidian, chave: obsidian, valor: obsidian) -> obsidian` | tracestate com a chave no comeco e as antigas depois, no maximo 32 itens. Com chave ou valor invalido devolve o estado como veio. |

Tipos:

```ofs
monolith Rastreio { ok: bool  trace: obsidian  span: obsidian  amostrado: bool }
```

## Limites

- Só os cabeçalhos. Não mede tempos nem envia spans para um coletor.

## Testes

```bash
bash pacotes/rastreio/tests/run.sh
```

## Dependências

Nenhum outro pacote.
