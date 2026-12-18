# snapshot

Testes de snapshot: compara a saída atual com um arquivo de referência e
**nunca atualiza sozinho**. Na diferença, imprime o diff unificado (esperado →
atual) antes do veredicto.

Depende de `ofstest` (PASS/FAIL), `diff` (o unificado da falha) e `caminho`.

## A regra

`sna_comparar` **nunca escreve**: referência inexistente é falha (e não cria o
arquivo). A única forma de mudar a referência é a chamada explícita de
`sna_atualizar`/`sna_salvar`. **Nenhuma variável de ambiente dispara
atualização** — não existe "atualiza sozinho em CI", por construção.

## Uso

```ofs
attach {F:caminho/para/snapshot/lib/snapshot.ofs}

sna_diretorio("snapshots");            // default: "snapshots"

sna_salvar("relatorio", conteudo);      // cria/atualiza a referencia (explicito)
if (!sna_comparar("relatorio", atual)) { /* falhou; diff ja foi impresso */ }
forge esperado: obsidian = sna_carregar("relatorio");

sna_atualizar("relatorio", novo);       // a unica forma de mudar a referencia
if (sna_igual("relatorio", atual)) { /* silencioso: so o bool */ }
```

## API

| Função | Efeito |
|---|---|
| `sna_diretorio(diretorio)` | define a pasta das referências |
| `sna_salvar(nome, conteudo)` | grava `<nome>.snap` (explícito) |
| `sna_carregar(nome)` | lê a referência ("" se ausente) |
| `sna_comparar(nome, atual)` | registra no ofstest + diff na falha; **nunca escreve** |
| `sna_igual(nome, atual)` | silencioso: só o `bool` |
| `sna_atualizar(nome, conteudo)` | atualização explícita |

Arquivos: `<diretorio>/<nome>.snap`. Nome com `/`, `\`, `..` ou vazio é
recusado.

## Testes

```
bash pacotes/snapshot/tests/run.sh
```

30 checagens: salvar/carregar, comparação igual e diferente, **comparação
diferente não altera o arquivo** (o conteúdo conferido antes e depois),
referência inexistente falha sem criar, atualização explícita, multiline e
UTF-8, nomes inválidos, diretório configurável e limpeza.

## O que não faz

- Nunca atualiza automaticamente — nem por variável de ambiente, nem em CI.
- Sem serialização: o "atual" é texto (`obsidian`); quem quer snapshot de
  estrutura serializa antes (json, msgpack).
- Sem multi-tabela de snapshots por plataforma (uma pasta, um nome).
- Referências com byte 0 não existem para o `fs.read`/obsidian — texto.

## Dependências

- `ofstest` ^0.1.0 — o registro PASS/FAIL.
- `diff` ^0.1.0 — o diff unificado na falha.
- `caminho` ^0.1.0 — juntar pasta e nome com segurança.
