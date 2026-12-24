# arvore-intervalos

Guarda intervalos de inteiros e acha os que cruzam um ponto ou uma faixa. Serve para agendas, reservas e trechos de texto.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {arvore_intervalos}`.

```ofs
attach {F:../lib/arvore_intervalos.ofs}

core main() {
    // reservas de uma sala, em minutos do dia
    forge a: ArvoreIntervalos = ai_nova();
    ai_insere(a, 540, 600, 1);     // 9h as 10h
    ai_insere(a, 630, 720, 2);     // 10h30 as 12h
    echo(ai_livre(a, 600, 630));   // true
    echo(ai_livre(a, 590, 640));   // false
    forge r: Array<AiItem> = ai_ponto(a, 700);
    forge x: AiItem = r[0];
    echo(x.id);                    // 2
}
```

## API

| Função | O que faz |
|---|---|
| `ai_nova() -> ArvoreIntervalos` | Arvore vazia. |
| `ai_insere(a: ArvoreIntervalos, inicio: stone, fim: stone, id: stone) -> bool` | Insere [inicio, fim). Devolve false se fim <= inicio (nada e inserido). A arvore e refeita na proxima consulta. |
| `ai_remove(a: ArvoreIntervalos, id: stone) -> stone` | Remove todos os intervalos com esse id. Devolve quantos sairam. |
| `ai_tamanho(a: ArvoreIntervalos) -> stone` | Quantos intervalos ha. |
| `ai_cruza(a: ArvoreIntervalos, inicio: stone, fim: stone) -> Array<AiItem>` | Intervalos que cruzam [inicio, fim), em ordem de inicio. Faixa vazia nao acha nada. |
| `ai_ponto(a: ArvoreIntervalos, p: stone) -> Array<AiItem>` | Intervalos que contem o ponto, em ordem de inicio. |
| `ai_livre(a: ArvoreIntervalos, inicio: stone, fim: stone) -> bool` | A faixa [inicio, fim) esta livre, sem cruzar nenhum intervalo? |

Tipos:

```ofs
monolith AiItem { inicio: stone  fim: stone  id: stone }
monolith ArvoreIntervalos { itens: Array<AiItem>  maior: Array<stone>  pronta: bool }
```

## Limites

- A primeira consulta depois de inserir ou remover refaz a árvore (O(n log n)). Intercalar muitas inserções com consultas fica lento.

## Testes

```bash
bash pacotes/arvore-intervalos/tests/run.sh
```

## Dependências

Pacotes: `ordenacao`.
