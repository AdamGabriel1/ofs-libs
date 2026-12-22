# flags

Liga e desliga funcionalidades por nome: para todos, para chaves escolhidas ou para uma porcentagem estável delas. Aumentar a porcentagem só acrescenta chaves.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {flags}`.

```ofs
attach {F:../lib/flags.ofs}

core main() {
    forge r: FlagsRes = flags_ler("tela-nova = 25% +ana\nmodo-escuro = sim\n");
    if (!r.ok) { echo(r.erro); return; }
    echo(flags_vale(r.flags, "modo-escuro"));             // true
    echo(flags_vale(r.flags, "tela-nova", "ana"));        // true: liberada na lista
    echo(flags_vale(r.flags, "nao-existe", "ana"));       // false: o padrao
}
```

## API

| Função | O que faz |
|---|---|
| `flags_novo() -> Flags` | Conjunto vazio. |
| `flags_liga(f: Flags, nome: obsidian, ligada: bool) -> void` | Liga ou desliga para todos. Desligada vence tudo, menos a lista `sim`. |
| `flags_percentual(f: Flags, nome: obsidian, centesimos: stone) -> void` | Liga para uma parte das chaves, em centesimos de por cento: 2550 = 25,5%. Aumentar o valor so acrescenta chaves; quem ja tinha continua tendo. Fora de 0..10000 e ajustado ao limite. |
| `flags_chave(f: Flags, nome: obsidian, chave: obsidian, ligada: bool) -> void` | Fixa a resposta para uma chave, acima da porcentagem. |
| `flags_balde(nome: obsidian, chave: obsidian) -> stone` | Posicao fixa da chave naquela flag, de 0 a 9999. Depende dos dois nomes: as mesmas pessoas nao sao sempre as primeiras. |
| `flags_vale(f: Flags, nome: obsidian, chave: obsidian = "", padrao: bool = false) -> bool` | A flag vale para esta chave? `padrao` responde quando a flag nao existe. |
| `flags_ler(texto: obsidian) -> FlagsRes` | Le flags de um texto, uma por linha: "nome = sim", "nome = nao" ou "nome = 25%", com chaves fixas depois ("+ana -beto"). "#" comeca comentario. ok=false aponta a linha errada. |

Tipos:

```ofs
monolith Flag { ligada: bool  percentual: stone  sim: Array<obsidian>  nao: Array<obsidian> }
monolith Flags { itens: Map<obsidian, Flag>  nomes: Array<obsidian> }
monolith FlagsRes { ok: bool  erro: obsidian  flags: Flags }
```

## Limites

- Sem painel nem atualização automática: releia o texto quando ele mudar.
- A porcentagem é aproximada e só faz sentido com muitas chaves diferentes.

## Testes

```bash
bash pacotes/flags/tests/run.sh
```

## Dependências

Nenhum outro pacote.
