# memcached

Guarda e busca valores em um servidor memcached, com troca condicional e contadores.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {memcached}`.

```ofs
attach {F:../lib/memcached.ofs}

core main() {
    forge c: Memcached = mc_conecta("127.0.0.1");
    if (!c.aberta) { quake c.erro; }
    mc_guarda(c, "usuario:7", "Ana", 300);
    forge v: McValor = mc_pega(c, "usuario:7");
    if (v.achou) { echo(v.valor); }
    mc_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `mc_conecta(host: obsidian = "127.0.0.1", porta: stone = 11211, prazo: stone = 5) -> Memcached` | Conecta. Confira c.aberta. |
| `mc_fecha(c: Memcached) -> void` | Encerra a conexao. |
| `mc_guarda(c: Memcached, chave: obsidian, valor: obsidian, segundos: stone = 0) -> bool` | Guarda um texto por `segundos` (0 = ate faltar espaco). O padrao do servidor e recusar valores acima de 1 MB. |
| `mc_cria(c: Memcached, chave: obsidian, valor: obsidian, segundos: stone = 0) -> bool` | Guarda so se a chave nao existir. true se guardou. |
| `mc_troca(c: Memcached, chave: obsidian, valor: obsidian, marca: stone, segundos: stone = 0) -> bool` | Guarda so se ninguem mudou o valor desde o mc_pega que deu a `marca`. |
| `mc_pega(c: Memcached, chave: obsidian) -> McValor` | Busca um valor. Se achou for false, olhe c.erro para separar ausencia (vazio) de falha. |
| `mc_apaga(c: Memcached, chave: obsidian) -> bool` | Apaga. true se a chave existia. |
| `mc_soma(c: Memcached, chave: obsidian, quanto: stone = 1) -> stone` | Soma `quanto` (pode ser negativo) a um valor numerico e devolve o novo, ou -1 se a chave nao existir ou nao for numero. O servidor nao desce de 0. Crie antes com mc_cria(c, chave, "0"). |

Tipos:

```ofs
monolith Memcached { fd: stone  aberta: bool  erro: obsidian  buf: *stone  i: stone  n: stone }
monolith McValor { achou: bool  valor: obsidian  marca: stone }
```

## Limites

- Valores são textos: um byte 0 gravado por outro cliente corta o valor.
- Um servidor por conexão, sem distribuir chaves (veja `hash-consistente`).
- Sem SASL nem TLS: mantenha o servidor em rede fechada.
- Testado contra um servidor falso, não contra um memcached real.

## Testes

```bash
bash pacotes/memcached/tests/run.sh
```

## Dependências

Nenhum outro pacote.
