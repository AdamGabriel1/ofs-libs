# idempotencia

Faz uma operação repetida com a mesma chave rodar uma vez só e devolver a mesma resposta: evita cobrança em dobro quando o cliente tenta de novo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {idempotencia}`.

```ofs
attach {F:../lib/idempotencia.ofs}

vein cobra() -> obsidian { echo("cobrando..."); return "pagamento 42"; }

core main() {
    forge g: Idempotencia = idem_novo();
    // o cliente mandou o mesmo pedido duas vezes: a cobranca roda uma so
    echo(idem_roda(g, "ana:7f3a", "POST /pagar 1000", 1700000000, cobra).resposta);
    echo(idem_roda(g, "ana:7f3a", "POST /pagar 1000", 1700000005, cobra).resposta);
}
```

## API

| Função | O que faz |
|---|---|
| `idem_novo(prazo: stone = 86400) -> Idempotencia` | Registro cujas chaves valem por `prazo` segundos (padrao 24 horas). |
| `idem_libera(g: Idempotencia, chave: obsidian) -> void` | Esquece uma chave. Use quando a operacao falhou sem efeito, para o cliente poder tentar de novo. |
| `idem_inicia(g: Idempotencia, chave: obsidian, pedido: obsidian, agora: stone) -> IdemRes` | Comeca uma operacao. `pedido` identifica o conteudo (metodo, caminho e corpo, ou um hash deles) e `agora` e o relogio em segundos. Junte a chave com o usuario autenticado ("ana:" + chave), para um cliente nao ler a resposta de outro. |
| `idem_conclui(g: Idempotencia, chave: obsidian, resposta: obsidian) -> bool` | Guarda a resposta da operacao que terminou. false se a chave nao estava em andamento. |
| `idem_roda(g: Idempotencia, chave: obsidian, pedido: obsidian, agora: stone, f: vein() -> obsidian) -> IdemRes` | Roda `f` uma vez por chave e devolve a resposta dela, tambem nas repeticoes. Se `f` lancar erro, a chave e liberada e o erro continua. |

Tipos:

```ofs
monolith Idempotencia { prazo: stone  impressao: Map<obsidian, obsidian>  pronta: Map<obsidian, bool>  resposta: Map<obsidian, obsidian>  vence: Map<obsidian, stone>  limpar_em: stone }
monolith IdemRes { situacao: obsidian  resposta: obsidian }
```

## Limites

- Só em memória e em um processo: não protege entre servidores nem depois de reiniciar.
- Se o processo travar no meio, a chave fica em "andamento" até vencer.

## Testes

```bash
bash pacotes/idempotencia/tests/run.sh
```

## Dependências

Nenhum outro pacote.
