# entrada-terminal

Perguntas, confirmações, seleção de opções e leitura de senha no terminal —
para CLIs interativos. Prompts em negrito via `cor-terminal`; a leitura vem da
stdlib `io` (`etch`), que não é dependência de registro.

## ler_senha: indisponível (e por quê)

`et_ler_senha` **recusa a execução e devolve `""`**, explicando o motivo no
stdout: conferido no código-fonte da linguagem, **a OFS não expõe controle de
eco do terminal** — nenhuma chamada `termios`/`tcsetattr`/`stty` em nenhuma
camada (`stdlib`, `fs_abi`, `xenolith`). Ler a senha com o eco ligado
vazaria os caracteres na tela; sem o controle de eco, não existe leitura
segura — então o pacote não lê nada. Quando a linguagem expor o controle, a
implementação entra aqui sem mudar a API (ver `docs/adr/0001-eco.md`).

## Uso

```ofs
attach {F:caminho/para/entrada-terminal/lib/entrada_terminal.ofs}

forge nome: obsidian = et_perguntar("Nome", "anonimo");   // vazio -> padrao
if (et_confirmar("Gravar", true)) { /* s/n/vazio */ }
forge cor: stone = et_selecionar("Cor", ["vermelho", "verde", "azul"]);
// cor e o indice (0..2) ou -1 em fim de entrada
forge senha: obsidian = et_ler_senha("Senha");           // "" + explicacao
```

## API

| Função | Saída |
|---|---|
| `et_perguntar(mensagem, padrao)` | texto digitado, ou `padrao` em vazio/fim de entrada |
| `et_confirmar(mensagem, padrao)` | `bool`; `s/sim/y/yes`/`n/nao/no` em caixa livre; vazio → `padrao`; inválida pergunta de novo |
| `et_selecionar(mensagem, opcoes)` | índice (0..) ou `-1` (fim de entrada / sem opções); inválida pergunta de novo |
| `et_ler_senha(mensagem)` | **`""`** com a explicação no stdout |

## Testes

```
bash pacotes/entrada-terminal/tests/run.sh
```

20 checagens (16 + 4 de fim de entrada). O `run.sh` alimenta o stdin com a
sequência exata de respostas: digitado/vazio com padrão, `s`/`n`/vazio nos dois
padrões, seleção válida/inválida-então-válida/vazia, sem opções, e o segundo
arquivo roda com `/dev/null` para o comportamento de fim de entrada.

## O que não faz

- **Não é TUI**: sem mouse, painéis, cursor positioning ou biblioteca de
  componentes.
- `et_ler_senha` não lê a senha — sem eco disponível, recusa (o motivo está
  acima).
- Sem histórico de respostas, sem validação de formato, sem máscara de
  digitação (`****`), sem limite de tentativas para `confirmar`/`selecionar`
  (perguntam até ter resposta válida ou fim de entrada).
- Não interage com argumentos de linha de comando (o `cli` do catálogo é para
  isso; aqui é conversa com o usuário na frente do processo).
- Sem timeout de resposta (o prazo é problema de quem chama).

## Dependências

- `cor-terminal` ^0.1.0 — negrito do enunciado (o modo ligado/desligado das
  cores é controlado pelo chamador, como o pacote pede).
- stdlib `io` (`etch`) — não é dependência de registro.
- O `cli` da proposta não entrou: prompts interativos não leem argumentos de
  linha de comando — declará-lo seria ruído no `ofs.claim`.
