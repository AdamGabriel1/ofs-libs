# classificador

Aprende com exemplos e decide a categoria de um texto novo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {classificador}`.

```ofs
attach {F:../lib/classificador.ofs}

core main() {
    forge c: Classificador = clas_novo();
    clas_ensina(c, "ganhe dinheiro rápido clique aqui", "spam");
    clas_ensina(c, "oferta imperdível clique e ganhe", "spam");
    clas_ensina(c, "reunião amanhã às dez", "normal");
    clas_ensina(c, "segue a ata da reunião", "normal");
    echo(clas_decide(c, "clique e ganhe um prêmio").classe);    // spam
    echo(clas_decide(c, "ata de amanhã").classe);               // normal
}
```

## API

| Função | O que faz |
|---|---|
| `clas_novo() -> Classificador` | Classificador sem exemplos. |
| `clas_palavras(texto: obsidian) -> Array<obsidian>` | Palavras do texto em minusculas; tudo que nao e letra nem numero separa. |
| `clas_ensina(c: Classificador, texto: obsidian, classe: obsidian) -> void` | Ensina um exemplo. |
| `clas_todas(c: Classificador, texto: obsidian) -> Array<ClasseRes>` | Todas as classes com a certeza de cada uma, da maior para a menor. As certezas somam 1. Lista vazia se nada foi ensinado. |
| `clas_decide(c: Classificador, texto: obsidian) -> ClasseRes` | Classe mais provavel. Com nada ensinado, classe "" e certeza 0. |

Tipos:

```ofs
monolith Classificador { classes: Array<obsidian>  textos: Array<stone>  palavras: Array<stone>  contagem: Map<obsidian, stone>  vocabulario: Map<obsidian, bool>  total: stone }
monolith ClasseRes { classe: obsidian  certeza: crystal }
```

## Limites

- A certeza costuma ser exagerada: use para comparar, não como probabilidade.
- Cada palavra conta sozinha: "não gostei" pesa como "gostei" mais "não".
- O modelo fica em memória; para guardar, salve os exemplos e ensine de novo.

## Testes

```bash
bash pacotes/classificador/tests/run.sh
```

## Dependências

Nenhum outro pacote.
