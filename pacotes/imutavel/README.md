# imutavel

Lista e mapa que nunca mudam: cada alteração devolve uma versão nova em O(log n), e as versões antigas continuam válidas. Serve para desfazer, comparar estados e passar dados sem medo de alteração.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {imutavel}`.

```ofs
attach {F:../lib/imutavel.ofs}

core main() {
    forge v1: ImLista<obsidian> = im_de<obsidian>(["leite", "pao"]);
    forge v2: ImLista<obsidian> = im_poe<obsidian>(v1, "cafe");
    echo(im_tamanho<obsidian>(v1));      // 2: a versao antiga nao mudou
    echo(im_tamanho<obsidian>(v2));      // 3
    forge m1: ImMapa<stone> = im_mapa_poe<stone>(im_mapa<stone>(), "ana", 10);
    forge m2: ImMapa<stone> = im_mapa_poe<stone>(m1, "ana", 20);
    echo(im_mapa_pega<stone>(m1, "ana", 0) + im_mapa_pega<stone>(m2, "ana", 0));   // 30
}
```

## API

| Função | O que faz |
|---|---|
| `im_lista<T>() -> ImLista<T>` | Lista vazia. |
| `im_de<T>(a: Array<T>) -> ImLista<T>` | Lista com os itens de um Array. |
| `im_tamanho<T>(l: ImLista<T>) -> stone` | Numero de itens. |
| `im_pega<T>(l: ImLista<T>, i: stone) -> T` | Item na posicao `i`. Fora da faixa e erro (quake), aqui e nas funcoes abaixo. |
| `im_poe<T>(l: ImLista<T>, v: T) -> ImLista<T>` | Nova lista com o item no fim. |
| `im_insere<T>(l: ImLista<T>, i: stone, v: T) -> ImLista<T>` | Nova lista com o item antes da posicao `i` (igual ao tamanho = no fim). |
| `im_troca<T>(l: ImLista<T>, i: stone, v: T) -> ImLista<T>` | Nova lista com o item `i` trocado. |
| `im_tira<T>(l: ImLista<T>, i: stone) -> ImLista<T>` | Nova lista sem o item `i`. |
| `im_array<T>(l: ImLista<T>) -> Array<T>` | Copia para um Array comum. |
| `im_mapa<T>() -> ImMapa<T>` | Mapa vazio, com chaves de texto. |
| `im_mapa_tamanho<T>(m: ImMapa<T>) -> stone` | Quantas chaves. |
| `im_mapa_tem<T>(m: ImMapa<T>, chave: obsidian) -> bool` | A chave existe? |
| `im_mapa_pega<T>(m: ImMapa<T>, chave: obsidian, padrao: T) -> T` | Valor da chave, ou `padrao`. |
| `im_mapa_poe<T>(m: ImMapa<T>, chave: obsidian, v: T) -> ImMapa<T>` | Novo mapa com a chave incluida ou trocada. |
| `im_mapa_tira<T>(m: ImMapa<T>, chave: obsidian) -> ImMapa<T>` | Novo mapa sem a chave. Chave ausente devolve um mapa igual. |
| `im_mapa_chaves<T>(m: ImMapa<T>) -> Array<obsidian>` | Chaves em ordem de bytes. |

Tipos:

```ofs
monolith ImNo<T> { chave: obsidian  valor: T  alt: stone  tam: stone  esq: ImNo<T>  dir: ImNo<T> }
monolith ImLista<T> { raiz: ImNo<T> }
monolith ImMapa<T> { raiz: ImNo<T> }
```

## Limites

- Só a estrutura é imutável. Se o item for um monolith ou um Array, quem alterar o item altera em todas as versões.
- As chaves do mapa são texto, em ordem de bytes.

## Testes

```bash
bash pacotes/imutavel/tests/run.sh
```

## Dependências

Nenhum outro pacote.
