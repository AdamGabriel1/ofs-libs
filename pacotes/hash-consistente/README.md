# hash-consistente

Divide chaves entre servidores de modo que incluir ou tirar um servidor mude só uma pequena parte delas. Serve para cache e particionamento.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {hash_consistente}`.

```ofs
attach {F:../lib/hash_consistente.ofs}

core main() {
    forge a: HashAnel = hc_novo();
    hc_inclui(a, "cache-1");
    hc_inclui(a, "cache-2");
    hc_inclui(a, "cache-3");
    forge antes: obsidian = hc_servidor(a, "usuario:42");
    hc_inclui(a, "cache-4");
    forge depois: obsidian = hc_servidor(a, "usuario:42");
    echo(depois == antes || depois == "cache-4");             // true
    echo(ofs_array_len(hc_servidores(a, "usuario:42", 2)));   // 2
}
```

## API

| Função | O que faz |
|---|---|
| `hc_novo(replicas: stone = 100) -> HashAnel` | Anel vazio. `replicas` e quantos pontos cada servidor de peso 1 ocupa: mais pontos, divisao mais igual. |
| `hc_posicao(s: obsidian) -> stone` | Posicao do texto no anel (0 a 2^60 - 1). |
| `hc_inclui(a: HashAnel, servidor: obsidian, peso: stone = 1) -> bool` | Inclui um servidor. `peso` 2 recebe o dobro das chaves de peso 1. false se o nome for vazio, ja existir ou o peso for menor que 1. |
| `hc_tira(a: HashAnel, servidor: obsidian) -> bool` | Tira um servidor. As chaves dele passam para os vizinhos no anel; as outras nao mudam. false se nao existir. |
| `hc_servidores(a: HashAnel, chave: obsidian, n: stone) -> Array<obsidian>` | Ate `n` servidores diferentes para a chave, em ordem de preferencia (o primeiro e o principal, os outros servem de copia). |
| `hc_servidor(a: HashAnel, chave: obsidian) -> obsidian` | Servidor da chave, ou "" se o anel estiver vazio. |

Tipos:

```ofs
monolith HashAnel { pontos: Array<stone>  donos: Array<obsidian>  replicas: stone }
```

## Limites

- Incluir um servidor custa O(pontos) por ponto novo: bom para dezenas de servidores, não para milhares.
- Quem divide o mesmo anel precisa usar os mesmos nomes, pesos e `replicas`.

## Testes

```bash
bash pacotes/hash-consistente/tests/run.sh
```

## Dependências

Nenhum outro pacote.
