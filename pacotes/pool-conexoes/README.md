# pool-conexoes

Pool genérico de conexões, ou de qualquer recurso caro de abrir, com limite, espera, teste antes do uso e descarte das ociosas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {pool_conexoes}`.

```ofs
attach {F:../lib/pool_conexoes.ofs}

monolith Conexao { id: stone }

forge proxima: stone = 0;
vein abre() -> Conexao { proxima = proxima + 1; forge c: Conexao; c.id = proxima; return c; }
vein viva(c: Conexao) -> bool { return c.id > 0; }
vein encerra(c: Conexao) -> void { echo("fecha " + c.id); }

core main() {
    forge p: Pool<Conexao> = pool_novo<Conexao>(5, 60000, abre, viva, encerra);
    forge i: stone = 0;
    while (i < 3) {
        // pega, usa e devolve, mesmo se der erro no meio
        pool_usa<Conexao>(p, 1000, geode (c: Conexao) -> bool { echo("usando " + c.id); return true; });
        i = i + 1;
    }
    pool_fecha<Conexao>(p);
}
```

## API

| Função | O que faz |
|---|---|
| `pool_novo<T>(max: stone, ocioso_ms: stone, cria: vein() -> T, boa: vein(T) -> bool, fecha: vein(T) -> void) -> Pool<T>` | Pool com no maximo `max` conexoes. `cria` abre uma, `boa` diz se ela ainda serve (tambem testa a recem-criada) e `fecha` encerra. Conexao parada ha mais de `ocioso_ms` e fechada (0 = nunca). |
| `pool_pega<T>(p: Pool<T>, espera_ms: stone = 0) -> PoolRes<T>` | Pega uma conexao, esperando ate `espera_ms` se todas estiverem em uso. Cada ok=true precisa de um pool_devolve. ok=false: limite esgotado, pool fechado ou conexao nova que nao passou no teste. |
| `pool_devolve<T>(p: Pool<T>, v: T, boa: bool = true) -> void` | Devolve uma conexao. Passe `boa` = false se ela deu erro: em vez de voltar ao pool, e fechada. |
| `pool_usa<T>(p: Pool<T>, espera_ms: stone, uso: vein(T) -> bool) -> obsidian` | Pega, usa e devolve. `uso` devolve false para descartar a conexao; se lancar erro, ela e fechada e o erro segue. Resultado: "" ou o motivo de nao ter conseguido uma conexao. |
| `pool_limpa<T>(p: Pool<T>) -> stone` | Fecha as conexoes livres paradas ha mais de `ocioso_ms`. Devolve quantas. Chame de tempos em tempos se o uso cair. |
| `pool_fecha<T>(p: Pool<T>) -> void` | Fecha o pool e as conexoes livres. As que estao em uso sao fechadas quando devolvidas. |
| `pool_info<T>(p: Pool<T>) -> PoolInfo` | Quantas conexoes estao em uso, livres e ja foram criadas desde o comeco. |

Tipos:

```ofs
monolith Pool<T> { cria: vein() -> T  boa: vein(T) -> bool  fecha: vein(T) -> void  max: stone  ocioso_ms: stone  livres: Array<T>  desde: Array<stone>  st: Array<stone>  trava: Clasp }
monolith PoolRes<T> { ok: bool  erro: obsidian  valor: T }
monolith PoolInfo { em_uso: stone  livres: stone  criadas: stone }
```

## Limites

- A espera por uma conexão livre consulta o pool a cada 2 ms, sem ordem de chegada.
- No `ofs run` as plumes não rodam em paralelo: esperar por uma conexão presa em outra plume só termina no prazo.

## Testes

```bash
bash pacotes/pool-conexoes/tests/run.sh
```

## Dependências

Nenhum outro pacote.
