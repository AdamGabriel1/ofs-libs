# Plano de projetos a partir da auditoria de 2026-12-12

Este plano sai da verificação e das correções feitas nos projetos OFS do usuário
(ofsweb, ofs-logging, ofsdap, ofsplay, ofsbench, ofs-language, ofs-workbench,
ofs-libs, ofs-rosetta-solutions, lumina-lex-vm, py2ofs). Cada projeto tem um
objetivo, um primeiro marco pequeno, a validação que prova que o marco ficou
pronto e o risco principal.

Ordem sugerida: primeiro o que fecha pendências (bug do compilador, testes de
sandbox), depois as ideias novas.

## 0. Pendências herdadas da auditoria

| Item | Projeto | Próximo passo | Validação |
|---|---|---|---|
| Bug `habit` sem `throw` quebra `ofs build` | ofs-upstream (compilador) | Proteger `emit_throw_check()` em `ofs/ofscc/llvmgen.ofs` (linhas ~5323 e ~5330) com `if (_throw_used)` e testar | `ofs build` do reprodutor do py2ofs passa; suíte do compilador sem regressão |
| Suíte LSP do ofs-language não completa | ofs-language | Diagnosticar o timeout de `npm run test:lsp` | `npm run test:lsp` termina com exit 0 |
| Testes de tempo do ofsbench sensíveis à carga | ofsbench | Rodar em máquina ociosa e, se necessário, afrouxar a asserção de tempo | Três rodadas seguidas com carga baixa |
| Licença Apache-2.0 nos projetos novos | ofs-logging, ofs-rosetta-solutions | Confirmar a escolha do autor | Sem ação técnica |
| Sem licença em ofs-libs (não confirmado) | ofs-libs | Decidir se o registro precisa de `LICENSE` | Sem ação técnica |

## 1. Pacotes novos para ofs-libs

**Objetivo:** ampliar o catálogo com bibliotecas pequenas e úteis.

Candidatos: `csv`, `toml`/`ini`, `uuid`, `sha256` (o `cod_sha1` já existe).

**Primeiro marco (csv):** ler e escrever CSV com aspas e quebras de linha dentro
de campos. Um arquivo `lib/csv.ofs`, testes em `tests/` e entrada no `registry.json`.

**Validação:** os casos de RFC 4180 (aspas duplicadas, campo vazio, quebra de linha
dentro de aspas) passam em `tests/run.sh`; `tools/` continua com 62 testes passando.

**Risco:** o formato tem variações. Documentar o subconjunto suportado no README.

## 2. ofs-logging → ofs-metrics

**Objetivo:** contadores, medidores e histogramas com exportação para JSON Lines,
reaproveitando o `logexport`.

**Primeiro marco:** contador thread-free (um único processo) com `incr`, `value` e
`export` para uma linha JSON por métrica.

**Validação:** teste de propriedades com `ofsprop` cobrindo que `incr` somado N
vezes dá N, e que a exportação é JSON válido (pode reutilizar o `_esc` corrigido).

**Risco:** sem concorrência real; deixar explícito no README.

## 3. ofsbench → ofsbench-ci

**Objetivo:** rodar benchmarks em CI e comparar com a execução anterior, avisando
regressão.

**Primeiro marco:** `ofsbench comparar` já existe; falta um modo que lê um JSON
guardado de uma execução anterior e falha com código de saída diferente de zero
se a mediana piorar além de um limite configurável.

**Validação:** teste com um JSON sintético de referência mais rápido e outro mais
lento, cobrindo o caminho de falha.

**Risco:** ruído de máquina compartilhada. Usar mediana de várias rodadas e limite
configurável, nunca um valor fixo em milissegundos.

## 4. py2ofs → fuzzer diferencial

**Objetivo:** gerar programas Python aleatórios pequenos, traduzir, rodar com
`ofs run` e comparar a saída com a do Python. Já existe a suíte de unidade; o
fuzzer aumenta a cobertura dos casos de tipo.

**Primeiro marco:** gerador de expressões aritméticas inteiras e textuais com
semente fixa, script `tools/fuzz.py`, relatório de divergências.

**Validação:** uma divergência conhecida (o `habit` acima, se o caso gerar um)
aparece no relatório; um lote de 200 programas roda sem divergência não explicada.

**Risco:** programas gerados podem bater em bugs do compilador que não são do
py2ofs. O relatório deve separar tradução errada de falha do compilador.

## 5. ofsplay → sandbox

**Objetivo:** executar código do playground sem acesso à rede e ao sistema de
arquivos do usuário. Hoje o `LIMITES.md` diz que isso não é imposto.

**Primeiro marco:** um modo de execução em container sem rede (`--network none`),
com o diretório de trabalho montado só leitura, e a opção documentada no README.

**Validação:** teste que tenta abrir uma conexão de rede e ler um arquivo fora da
pasta de trabalho, e espera falha nos dois.

**Risco:** depende de Docker ou Podman no ambiente do usuário. Deixar o modo sem
container como padrão de desenvolvimento e marcar o modo seguro como obrigatório
para exposição fora de `127.0.0.1`.

## 6. ofs-language → diagnósticos no LSP

**Objetivo:** mostrar avisos e navegação além do erro de compilação.

**Primeiro marco:** publicar diagnósticos de aviso (não só erro) vindos do
compilador, com a posição correta.

**Validação:** um teste do LSP que abre um arquivo com aviso e confere que o
diagnóstico chega com linha e coluna.

**Risco:** o `test:lsp` atual já não completa; resolver a pendência da seção 0
antes de adicionar testes novos.

## 7. ofs-rosetta-solutions → mais exercícios

**Objetivo:** crescer a coleção com novas tarefas do Rosetta Code.

**Primeiro marco:** cinco exercícios novos, cada um com `.ofs` e `.expected`,
e linha no README.

**Validação:** `ofs test .` passa com todos.

**Risco:** licença. Os enunciados são GFDL; as soluções estão sob Apache-2.0
(ver LICENSE). Confirmar se isso é aceitável antes de publicar.

## 8. Contribuição ao ofs-upstream

**Objetivo:** levar o bug do `habit` ao compilador como um PR com teste mínimo.

**Primeiro marco:** issue com a reprodução de cinco linhas, a versão `ofs` 3.0.13
e a causa provável nas linhas citadas de `llvmgen.ofs`.

**Validação:** o PR inclui um teste que falha antes da correção e passa depois.

**Risco:** o ofs-upstream não é do usuário; a contribuição depende do dono aceitar.

## Ordem sugerida de execução

1. Seção 0, bug do compilador e suíte LSP (fecha pendências).
2. Seção 5, sandbox do ofsplay (fecha uma lacuna documentada).
3. Seção 1, pacote csv (ganho rápido no catálogo).
4. Seção 4, fuzzer do py2ofs (ajuda a achar bugs como o do `habit`).
5. Seções 2, 3, 6, 7 e 8 conforme interesse.
