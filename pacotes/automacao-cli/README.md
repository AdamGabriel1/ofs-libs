# automacao-cli

Executa tarefas de projeto descritas em `tarefas.toml`, na ordem das dependências, e pula o que já está em dia. É biblioteca e programa: `ofs run pacotes/automacao-cli/automacao.ofs -- <tarefa>`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {automacao_cli}`.

```ofs
attach {F:../lib/automacao_cli.ofs}

core main() {
    forge a: Automacao = auto_le("[build]\ndescricao = \"compila\"\ncomando = [\"echo\", \"compilando\"]\n[test]\ndepende = [\"build\"]\ncomando = [\"echo\", \"testando\"]\n");
    if (!a.ok) { echo(a.erro); return; }
    forge r: AutoRes = auto_roda(a, ["test"], geode (linha: obsidian) -> void { echo(linha); });
    echo(r.ok);
}
```

## API

| Função | O que faz |
|---|---|
| `auto_le(texto: obsidian) -> Automacao` | Le o arquivo de tarefas. ok=false explica o erro: sintaxe, campo desconhecido, dependencia que nao existe ou ciclo. |
| `auto_plano(a: Automacao, nomes: Array<obsidian>) -> AutoPlano` | Ordem de execucao das tarefas pedidas e de tudo de que dependem, sem repetir. |
| `auto_roda(a: Automacao, nomes: Array<obsidian>, avisa: vein(obsidian) -> void, forca: bool = false) -> AutoRes` | Executa as tarefas em ordem e para na primeira falha. Tarefa com `saidas` mais novas que as `entradas` e pulada, a menos que uma dependencia tenha rodado ou `forca` seja true. `avisa` recebe cada linha do andamento. |
| `auto_lista(a: Automacao) -> obsidian` | Lista das tarefas com a descricao, para mostrar na tela. |
| `auto_principal(args: Array<obsidian>) -> stone` | Programa inteiro: recebe os argumentos ja sem o nome do programa e devolve o codigo de saida (0 certo, 1 tarefa falhou, 2 uso errado). |

Tipos:

```ofs
monolith AutoTarefa { nome: obsidian  descricao: obsidian  comando: Array<obsidian>  depende: Array<obsidian>  entradas: Array<obsidian>  saidas: Array<obsidian>  limite: stone }
monolith Automacao { ok: bool  erro: obsidian  tarefas: Array<AutoTarefa>  indice: Map<obsidian, stone> }
monolith AutoPlano { ok: bool  erro: obsidian  ordem: Array<obsidian> }
monolith AutoRes { ok: bool  erro: obsidian  feitas: Array<obsidian>  em_dia: Array<obsidian> }
```

## Notas

- Os comandos são listas e não passam por shell, então `$VAR`, `|` e `*` não têm efeito. Para usar shell, escreva `["sh", "-c", "..."]`.
- O arquivo de tarefas executa programas: rode só os de confiança, como um `Makefile`.

## Limites

- As tarefas rodam uma por vez. A saída aparece quando o comando termina, não durante.
- Valem os limites do pacote `toml`: cada lista numa linha só, sem escapes nas aspas, e itens vazios são descartados.

## Testes

```bash
bash pacotes/automacao-cli/tests/run.sh
```

## Dependências

Pacotes: `observa-arquivos`, `processo`, `toml`. `timeout` (coreutils) e Linux, por causa de `processo` e `observa-arquivos`.
