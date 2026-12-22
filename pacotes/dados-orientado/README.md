# dados-orientado

Entidades, componentes e sistemas (ECS): os dados ficam em colunas, uma por tipo de componente, e as consultas percorrem só as entidades que têm o que foi pedido.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {dados_orientado}`.

```ofs
attach {F:../lib/dados_orientado.ofs}

monolith Posicao { x: crystal  y: crystal }

vein posicao(x: crystal, y: crystal) -> Posicao { forge p: Posicao; p.x = x; p.y = y; return p; }

core main() {
    forge m: EcsMundo = ecs_mundo();
    forge pos: EcsColuna<Posicao> = ecs_coluna<Posicao>();
    forge vida: EcsColuna<stone> = ecs_coluna<stone>();

    forge jogador: stone = ecs_cria(m);
    ecs_poe<Posicao>(m, pos, jogador, posicao(0.0, 0.0));
    ecs_poe<stone>(m, vida, jogador, 100);
    forge arvore: stone = ecs_cria(m);
    ecs_poe<Posicao>(m, pos, arvore, posicao(5.0, 2.0));

    // sistema: anda quem tem posicao e vida
    cycle (e in ecs_e<stone>(ecs_com<Posicao>(m, pos), vida)) {
        forge p: Posicao = ecs_pega<Posicao>(pos, e);
        ecs_poe<Posicao>(m, pos, e, posicao(p.x + 1.0, p.y));
    }
    echo(ecs_pega<Posicao>(pos, jogador).x);      // 1.0
    echo(ecs_pega<Posicao>(pos, arvore).x);       // 5.0
}
```

## API

| Função | O que faz |
|---|---|
| `ecs_mundo() -> EcsMundo` | Mundo vazio. |
| `ecs_cria(m: EcsMundo) -> stone` | Cria uma entidade. |
| `ecs_viva(m: EcsMundo, e: stone) -> bool` | A entidade ainda existe? |
| `ecs_destroi(m: EcsMundo, e: stone) -> bool` | Destroi a entidade. Os componentes dela somem das consultas na hora; a memoria volta com ecs_limpa. Devolve false se ja nao existia. |
| `ecs_total(m: EcsMundo) -> stone` | Quantas entidades existem. |
| `ecs_coluna<T>() -> EcsColuna<T>` | Coluna para um tipo de componente. |
| `ecs_indice<T>(c: EcsColuna<T>, e: stone) -> stone` | Posicao do componente da entidade nos dados da coluna, ou -1. |
| `ecs_poe<T>(m: EcsMundo, c: EcsColuna<T>, e: stone, v: T) -> void` | Da (ou troca) o componente de uma entidade viva. Entidade morta e erro (quake). |
| `ecs_tem<T>(c: EcsColuna<T>, e: stone) -> bool` | A entidade tem o componente? |
| `ecs_pega<T>(c: EcsColuna<T>, e: stone) -> T` | Componente da entidade. Sem ele e erro (quake). Monolith e entregue para leitura; grave a mudanca com ecs_poe ou ecs_muda. |
| `ecs_tira<T>(c: EcsColuna<T>, e: stone) -> bool` | Tira o componente. Devolve false se nao tinha. |
| `ecs_limpa<T>(m: EcsMundo, c: EcsColuna<T>) -> stone` | Libera os componentes de entidades destruidas. Devolve quantos. |
| `ecs_com<T>(m: EcsMundo, c: EcsColuna<T>) -> Array<stone>` | Entidades vivas que tem o componente. A lista e uma copia: pode criar, destruir e trocar componentes enquanto a percorre. |
| `ecs_e<T>(lista: Array<stone>, c: EcsColuna<T>, tem: bool = true) -> Array<stone>` | Das entidades da lista, as que tambem tem (ou, com `tem` = false, nao tem) o componente. Encadeie para juntar varias colunas, comecando pela menor. |
| `ecs_muda<T>(m: EcsMundo, c: EcsColuna<T>, f: vein(stone, T) -> T) -> void` | Troca o componente de cada entidade viva pelo que `f` devolver. `f` recebe a entidade e o valor atual, e nao deve por nem tirar componentes desta coluna. |

Tipos:

```ofs
monolith EcsMundo { geracao: Array<stone>  vivo: Array<bool>  livres: Array<stone> }
monolith EcsColuna<T> { dados: Array<T>  donos: Array<stone>  onde: Array<stone> }
```

## Limites

- A consulta junta colunas uma a uma. Não há ordem garantida entre as entidades.
- Colunas não sabem que uma entidade morreu até você chamar `ecs_limpa`; as consultas já a ignoram.

## Testes

```bash
bash pacotes/dados-orientado/tests/run.sh
```

## Dependências

Nenhum outro pacote.
