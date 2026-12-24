# count-min

Conta quantas vezes cada texto apareceu em um fluxo grande sem guardar os textos: páginas mais vistas, IPs insistentes, termos buscados.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {count_min}`.

```ofs
attach {F:../lib/count_min.ofs}

core main() {
    forge s: CountMin = cm_novo();
    cm_soma(s, "/inicio", 120);
    cm_soma(s, "/contato");
    cm_soma(s, "/inicio");
    echo(cm_conta(s, "/inicio"));    // 121
    echo(s.total);                   // 122
}
```

## API

| Função | O que faz |
|---|---|
| `cm_novo(largura: stone = 2048, linhas: stone = 5) -> CountMin` | Tabela com `linhas` linhas de `largura` contadores. O erro passa de 2,72 * total / largura com chance de no maximo 1 em 2,72^linhas. |
| `cm_soma(s: CountMin, t: obsidian, n: stone = 1) -> void` | Soma `n` (zero ou mais) as aparicoes de `t`. |
| `cm_conta(s: CountMin, t: obsidian) -> stone` | Estimativa de quantas vezes `t` apareceu. |
| `cm_junta(a: CountMin, b: CountMin) -> bool` | Soma em `a` as contagens de `b`, por exemplo de outro servidor. false, sem mudar nada, se os tamanhos forem diferentes. |

Tipos:

```ofs
monolith CountMin { largura: stone  linhas: stone  total: stone  c: Array<stone> }
```

## Limites

- A estimativa pode passar do real, nunca ficar abaixo.
- Não lista quais textos apareceram; guarde os candidatos à parte.
- Quem escolhe os textos pode forçar colisões: não use como única defesa contra abuso.

## Testes

```bash
bash pacotes/count-min/tests/run.sh
```

## Dependências

Nenhum outro pacote.
