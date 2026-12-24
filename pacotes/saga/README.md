# saga

Coordena operações em sistemas que não dividem uma transação: reservar estoque, cobrar, agendar a entrega. Se uma falha, desfaz as anteriores.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {saga}`.

```ofs
attach {F:../lib/saga.ofs}

vein reserva() -> bool { echo("reserva o estoque"); return true; }
vein devolve() -> bool { echo("devolve o estoque"); return true; }
vein cobra() -> bool { echo("cobra o cartao"); return false; }

core main() {
    forge s: Saga = saga_nova();
    saga_passo(s, "estoque", reserva, devolve);
    saga_passo(s, "pagamento", cobra, saga_nada);
    forge r: SagaRes = saga_roda(s);
    echo(r.ok, " ", r.falhou);    // false pagamento
}
```

## API

| Função | O que faz |
|---|---|
| `saga_nova() -> Saga` | Saga vazia. |
| `saga_passo(s: Saga, nome: obsidian, faz: vein() -> bool, desfaz: vein() -> bool) -> void` | Acrescenta um passo. `faz` devolve false ou lanca erro (quake) se falhar, e nesse caso nao pode ter deixado efeito. `desfaz` devolve true se conseguiu desfazer. |
| `saga_nada() -> bool` | Para passo que nao tem o que desfazer: use como `desfaz`. |
| `saga_roda(s: Saga, tentativas: stone = 3) -> SagaRes` | Roda os passos na ordem. Cada `desfaz` e tentado ate `tentativas` vezes, e um que falhe nao impede os outros. |

Tipos:

```ofs
monolith SagaPasso { nome: obsidian  faz: vein() -> bool  desfaz: vein() -> bool }
monolith Saga { passos: Array<SagaPasso> }
monolith SagaRes { ok: bool  falhou: obsidian  erro: obsidian  desfeitos: Array<obsidian>  pendentes: Array<obsidian> }
```

## Limites

- O andamento fica só em memória: uma queda no meio deixa passos sem desfazer.
- Um passo por vez, sem paralelismo.
- Entre um passo e a compensação, outros podem ver o estado intermediário.

## Testes

```bash
bash pacotes/saga/tests/run.sh
```

## Dependências

Nenhum outro pacote.
