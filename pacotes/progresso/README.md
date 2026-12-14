# progresso

Barra de progresso, percentual e spinner para saída de terminal (build, download, testes).

> **Fora do registro.** Este pacote não está em `registry.json`, não tem commit nem release. Não é instalável pelo registro até ser incluído.

- Código: `lib/`. Entrada: `lib/progresso.ofs`.
- Testes: `bash pacotes/progresso/tests/run.sh`.
- Estado: beta, versão 0.1.0, fora do registro.
- Dependência: `cor-terminal` (`attach {F:../../cor-terminal/lib/cor_terminal.ofs}`). Sem outras.
- Licença: Apache 2.0.

## Detecção de terminal

A linguagem OFS não tem `isatty` (confirmado nas docs e no código do `cor-terminal` e no ADR 0001 dele; o `reporter` do compilador também anota isso como pendente). Por isso a biblioteca **não detecta** se a saída é um terminal. O chamador informa:

- `progresso_ativa(true)`: saída é terminal. Liga a animação e, se `NO_COLOR` estiver ausente ou vazio, as cores.
- `progresso_ativa(false)`: não é terminal (pipe, arquivo, CI). Nada de códigos de controle.

O padrão, sem chamada, é não-terminal.

## Uso

```
attach {F:lib/progresso.ofs}

progresso_ativa(true);
forge i: stone = 0;
while (i <= 10) {
    // quadro: texto para escrever sem quebra de linha (ver "Limites")
    forge quadro: obsidian = progresso_quadro(progresso_spinner(i) + " " + progresso_linha("baixa", i, 10, 20));
    i = i + 1;
}
progresso_final("baixa concluida");   // uma linha final, sempre
```

## Funções

| Função | Devolve |
| --- | --- |
| `progresso_ativa(tty: bool)` / `progresso_tty()` | define / lê o modo (padrão: não-terminal) |
| `progresso_percentual(atual, total)` | inteiro de 0 a 100; acima do total é limitado a 100; total ≤ 0 dá 0 |
| `progresso_barra(atual, total, largura)` | `[##----]` com `largura` células; vazio se `largura ≤ 0` |
| `progresso_linha(rotulo, atual, total, largura)` | `rotulo [barra] NN%` |
| `progresso_spinner(i)` | um de `| / - \` em ciclo; índice negativo também cai no ciclo |
| `progresso_quadro(linha)` | em terminal: `CR + linha + ESC[K`; fora dele: `""` |
| `progresso_final(linha)` | `echo` de uma linha; em terminal sobrescreve o quadro |

## Limites

- **Escrita sem quebra de linha não verificada.** `echo` sempre quebra linha, e não achei nas docs locais uma função de escrita sem quebra que `ofs run` exporte. Por isso `progresso_quadro` só devolve o texto: o chamador o escreve com a saída que tiver. Sem essa escrita a animação não aparece; `progresso_final` funciona sozinho.
- Cor só verde na parte cheia (`cor_fg_256`, cor 2), e só com `cor_ativa` ligado. Sem cores RGB ou configuráveis.
- Sem percentual com casas decimais, sem tempo estimado, sem rótulo com largura fixa.
- Largura do rótulo não é ajustada; texto longo estoura a linha.
- Não lê o tamanho do terminal.

Não há `CHANGELOG.md` nem `LICENSE` neste pacote ainda; o modelo `tabela` os tem.
