# trava-distribuida

Garante que só um processo por vez faça um trabalho, mesmo em máquinas diferentes. Se o dono cair, a trava se solta sozinha.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {trava_distribuida}`.

```ofs
attach {F:../lib/trava_distribuida.ofs}

core main() {
    forge c: RedisConn = redis_conectar("127.0.0.1", 6379, redis_limites_padrao());
    // ate 30 s de trabalho, esperando no maximo 5 s pela vez
    forge t: Trava = trava_espera(c, "fechamento-do-dia", 30000, 5000);
    if (t.ok) {
        echo("so um processo por vez chega aqui");
        trava_solta(c, t);
    }
    redis_fechar(c);
}
```

## API

| Função | O que faz |
|---|---|
| `trava_pega(c: RedisConn, nome: obsidian, prazo_ms: stone) -> Trava` | Tenta pegar a trava uma vez. Se o dono cair, ela se solta em `prazo_ms`: escolha mais que o tempo normal do trabalho e renove se passar. Se ok for false e erro vazio, outro esta com ela. |
| `trava_espera(c: RedisConn, nome: obsidian, prazo_ms: stone, espera_ms: stone) -> Trava` | Tenta ate conseguir ou passar `espera_ms`, com pausas sorteadas para os concorrentes nao baterem juntos. |
| `trava_resta(t: Trava) -> stone` | Milissegundos que ainda restam. Confira antes de um passo sem volta: 0 quer dizer que outro ja pode ter entrado. |
| `trava_renova(c: RedisConn, t: Trava, prazo_ms: stone) -> bool` | Estende o prazo para `prazo_ms` a partir de agora. false se a trava ja tinha vencido: pare o trabalho. |
| `trava_solta(c: RedisConn, t: Trava) -> bool` | Solta. false se ela ja tinha vencido, caso em que outro pode ter trabalhado ao mesmo tempo. Nunca solta a trava de outro. |

Tipos:

```ofs
monolith Trava { ok: bool  erro: obsidian  nome: obsidian  marca: obsidian  vence: stone }
```

## Limites

- Um só servidor Redis: não é o Redlock. Se o Redis trocar de réplica, dois processos podem ficar com a mesma trava.
- Uma pausa longa do processo pode passar do prazo: confira `trava_resta` antes de um passo sem volta e, se o erro for grave, proteja também no banco.
- Sem fila: quem espera entra em ordem qualquer.
- Só Redis; não há versão sobre `postgres`.
- Testado contra um servidor falso, não contra um Redis real.

## Testes

```bash
bash pacotes/trava-distribuida/tests/run.sh
```

## Dependências

- `redis`
