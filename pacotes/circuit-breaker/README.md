# circuit-breaker

Disjuntor para chamadas a serviços externos: depois de algumas falhas seguidas para de chamar, espera e testa de novo. Funciona junto com o pacote `retry`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {circuit_breaker}`.

```ofs
attach {F:../lib/circuit_breaker.ofs}

vein chama_api() -> bool { return false; }        // aqui entraria o pedido HTTP

core main() {
    forge d: Disjuntor = disj_novo(2, 30000);      // abre com 2 falhas, espera 30 s
    forge i: stone = 0;
    while (i < 3) {
        forge r: DisjRes = disj_executa(d, chama_api);
        if (r.recusado) { echo("servico fora, nem tentei"); } else { echo("falhou"); }
        i = i + 1;
    }
    echo(d.estado);                                // aberto
}
```

## API

| Função | O que faz |
|---|---|
| `disj_novo(limite: stone, espera_ms: stone, testes: stone = 1) -> Disjuntor` | Abre depois de `limite` falhas seguidas; espera `espera_ms` e entao fecha com `testes` sucessos seguidos. Valores menores que 1 viram 1 (espera negativa vira 0). |
| `disj_permite(d: Disjuntor) -> bool` | Pode chamar agora? Em `aberto`, passa a `meio-aberto` quando a espera acaba. Cada true precisa ser seguido de disj_sucesso ou disj_falha. |
| `disj_permite_em(d: Disjuntor, agora: stone) -> bool` | Igual a `disj_permite`, com o relogio dado em milissegundos (para testes). |
| `disj_sucesso(d: Disjuntor) -> void` | Registra que a chamada deu certo. |
| `disj_falha(d: Disjuntor) -> void` | Registra que a chamada falhou. |
| `disj_falha_em(d: Disjuntor, agora: stone) -> void` | Igual a `disj_falha`, com o relogio dado em milissegundos. |
| `disj_executa(d: Disjuntor, operacao: vein() -> bool) -> DisjRes` | Executa a operacao (true = sucesso) se o disjuntor deixar. `recusado` diz que ela nem foi chamada. Erro lancado com quake conta como falha e segue adiante. |
| `disj_executa_retry(d: Disjuntor, tentativas: stone, base_ms: stone, prazo_ms: stone, operacao: vein() -> bool) -> DisjRes` | Executa com novas tentativas do pacote retry; o disjuntor conta uma falha so depois de todas falharem. |

Tipos:

```ofs
monolith Disjuntor { limite: stone  espera_ms: stone  testes: stone  estado: obsidian  falhas: stone  acertos: stone  em_teste: stone  aberto_em: stone }
monolith DisjRes { ok: bool  recusado: bool }
```

## Limites

- O estado vive no processo e não tem trava: não compartilhe um disjuntor entre threads.
- Conta falhas seguidas, não a porcentagem de falhas em uma janela.

## Testes

```bash
bash pacotes/circuit-breaker/tests/run.sh
```

## Dependências

Pacotes: `retry`.
