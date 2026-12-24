# chave-api

Gera chaves de API, guarda só o hash e confere cada requisição, com validade, permissões e revogação.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {chave_api}`.

```ofs
attach {F:../lib/chave_api.ofs}

core main() {
    forge n: ChaveNova = capi_nova("loja", "cliente 7", ["pedidos:ler"]);
    // guarde n.registro no banco e mostre n.chave uma unica vez
    echo(capi_mascara(n.chave));
    // na requisicao: busque o registro por capi_id(chave) e confira
    echo(capi_confere(n.chave, n.registro, 1700000000) == "");    // true
    echo(capi_pode(n.registro, "pedidos:apagar"));                // false
}
```

## API

| Função | O que faz |
|---|---|
| `capi_nova(prefixo: obsidian, dono: obsidian, permissoes: Array<obsidian>, expira: stone = 0) -> ChaveNova` | Chave nova. O `prefixo` (letras minusculas e numeros) ajuda a reconhecer a chave em um vazamento: use o nome do produto e do ambiente, como "lojaprod". |
| `capi_id(chave: obsidian) -> obsidian` | Id dentro da chave recebida, para buscar o registro no banco. "" se o texto nao tiver o formato. |
| `capi_confere(chave: obsidian, r: ChaveApi, agora: stone) -> obsidian` | Confere a chave recebida contra o registro. Devolve "" se vale ou o motivo: "invalida", "revogada" ou "expirada". `agora` em segundos. Para o cliente, responda sempre o mesmo 401; o motivo e para o log. |
| `capi_pode(r: ChaveApi, permissao: obsidian) -> bool` | O registro tem essa permissao? "*" vale para todas e "pedidos:*" para as que comecam com "pedidos:". |
| `capi_mascara(chave: obsidian) -> obsidian` | Forma curta para telas e logs: prefixo e id, sem o segredo. "" se nao for uma chave. |

Tipos:

```ofs
monolith ChaveApi { id: obsidian  hash: obsidian  dono: obsidian  permissoes: Array<obsidian>  expira: stone  revogada: bool }
monolith ChaveNova { chave: obsidian  registro: ChaveApi }
```

## Limites

- O pacote não grava nada: guarde os registros no seu banco, com `id` como chave.
- A chave vale como senha: só trafegue por HTTPS e nunca a registre em log. Use `capi_mascara`.
- Não limita tentativas; combine com `ratelimit`.
- Não passou por auditoria de segurança externa.

## Testes

```bash
bash pacotes/chave-api/tests/run.sh
```

## Dependências

- `hmac`
