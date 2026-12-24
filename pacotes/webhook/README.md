# webhook

Assina e confere webhooks no padrão [Standard Webhooks](https://www.standardwebhooks.com): HMAC-SHA256 com identificador e instante.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {webhook}`.

```ofs
attach {chrono}
attach {F:../lib/webhook.ofs}

core main() {
    forge segredo: obsidian = wh_segredo();    // combine uma vez com quem recebe e guarde
    forge corpo: obsidian = "{\"pedido\":42}";
    forge agora: stone = chrono.unix();

    // quem envia
    forge assinatura: obsidian = wh_assina(segredo, "msg_1", agora, corpo);

    // quem recebe
    forge r: WhRes = wh_confere(segredo, "msg_1", "" + agora, assinatura, corpo, chrono.unix());
    echo(r.ok);        // true
    r = wh_confere(segredo, "msg_1", "" + agora, assinatura, "{\"pedido\":43}", chrono.unix());
    echo(r.erro);      // assinatura nao confere
}
```

## API

| Função | O que faz |
|---|---|
| `wh_segredo() -> obsidian` | Segredo novo, de 32 bytes aleatorios. |
| `wh_assina(segredo: obsidian, id: obsidian, instante: stone, corpo: obsidian) -> obsidian` | Assinatura "v1,<base64>" do conteudo. "" se o segredo ou o id forem invalidos. O id nao pode ter ponto nem espaco: isso confundiria o que foi assinado. |
| `wh_confere(segredo: obsidian, id: obsidian, instante: obsidian, assinatura: obsidian, corpo: obsidian, agora: stone, tolerancia: stone = 300) -> WhRes` | Confere um webhook recebido. `instante` e `assinatura` sao os textos dos cabecalhos, `corpo` e o corpo exatamente como chegou e `agora` e o relogio em segundos. O cabecalho pode ter varias assinaturas separadas por espaco (troca de segredo): basta uma servir. `tolerancia` vale para o passado e para o futuro. |
| `wh_cabecalhos(segredo: obsidian, id: obsidian, instante: stone, corpo: obsidian) -> Array<obsidian>` | Os tres cabecalhos para enviar, no formato "Nome: valor" que o http-cliente usa. Lista vazia se o segredo ou o id forem invalidos. |

Tipos:

```ofs
monolith WhRes { ok: bool  erro: obsidian }
```

## Limites

- Só assinatura simétrica (`v1`); a assimétrica (`v1a`, Ed25519) é ignorada.
- Dentro da tolerância, a mesma mensagem pode chegar de novo: guarde os ids já tratados.
- Não serve para os formatos próprios do Stripe e do GitHub.
- Corpo com byte zero não é suportado.

## Testes

```bash
bash pacotes/webhook/tests/run.sh
```

## Dependências

Pacotes: `codificacao`, `hmac`.
