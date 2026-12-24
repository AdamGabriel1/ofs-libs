# hyperloglog

Estima quantos itens diferentes passaram, com memória fixa e erro típico de 0,8%. Serve para visitantes únicos e consultas distintas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {hyperloglog}`.

```ofs
attach {F:../lib/hyperloglog.ofs}

core main() {
    forge h: Hll = hll_novo();
    hll_soma(h, "ana");
    hll_soma(h, "bia");
    hll_soma(h, "ana");
    echo(hll_conta(h));    // 2
}
```

## API

| Função | O que faz |
|---|---|
| `hll_novo(p: stone = 14) -> Hll` | Contador vazio com 2^p registradores, p de 4 a 16 (fora disso e quake). |
| `hll_soma(h: Hll, item: obsidian) -> void` | Conta o item. Repetir o mesmo item nao muda nada. |
| `hll_conta(h: Hll) -> stone` | Estimativa de itens diferentes. Contagem pequena usa a contagem linear, que e mais exata nessa faixa. |
| `hll_junta(a: Hll, b: Hll) -> bool` | Junta `b` em `a`: `a` passa a contar a uniao dos dois. false se o p for diferente (nada muda). |
| `hll_bytes(h: Hll) -> Array<stone>` | Registradores como bytes, para gravar ou enviar. |
| `hll_de_bytes(b: Array<stone>) -> Hll` | Refaz o contador a partir de hll_bytes. Tamanho ou valor impossivel e quake. |

Tipos:

```ofs
monolith Hll { p: stone  reg: Array<stone> }
```

## Limites

- O resultado é uma estimativa. Para contagem exata, use um conjunto.
- Não use para limites de segurança: quem escolhe as entradas consegue distorcer a conta.
- Na memória cada registrador ocupa 8 bytes: 128 KB com `p = 14`.

## Testes

```bash
bash pacotes/hyperloglog/tests/run.sh
```

## Dependências

Nenhum outro pacote.
