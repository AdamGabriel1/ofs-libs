# atores

Atores com estado próprio que conversam só por mensagens, com resposta, reinício depois de falha e registro das mensagens perdidas. O escalonador roda em ordem de chegada, então o resultado é sempre o mesmo.

## Uso

Com o pacote instalado:

```ofs
attach {atores}
attach {map}

vein conta_inicia(e: Map<obsidian, obsidian>) -> void { e.set("saldo", "0"); }
vein conta_trata(c: AtorCtx) -> void {
    forge saldo: stone = ofs_obsidian_to_stone(c.estado.get("saldo", "0"));
    if (c.tipo == "deposita") { c.estado.set("saldo", "" + (saldo + ofs_obsidian_to_stone(c.corpo))); }
    if (c.tipo == "saldo") { ator_responde(c, "resposta", "" + saldo); }
}
vein nada(e: Map<obsidian, obsidian>) -> void { }
vein tela(c: AtorCtx) -> void {
    if (c.tipo == "pergunta") { ator_manda(c, ator_acha(c.sis, "conta"), "saldo", ""); }
    if (c.tipo == "resposta") { echo("saldo: " + c.corpo); }
}

core main() {
    forge s: Atores = atores_novo();
    forge conta: stone = ator_cria(s, "conta", conta_inicia, conta_trata);
    forge t: stone = ator_cria(s, "tela", nada, tela);
    ator_envia(s, conta, "deposita", "50");
    ator_envia(s, conta, "deposita", "20");
    ator_envia(s, t, "pergunta", "");
    atores_roda(s);                       // saldo: 70
}
```

## O que faz

| Função | O que faz |
|---|---|
| `atores_novo() -> Atores` | Sistema vazio. |
| `ator_cria(s: Atores, nome: obsidian, inicia: vein(Map<obsidian, obsidian>) -> void, trata: vein(AtorCtx) -> void, reinicios: stone = 3) -> stone` | Cria um ator. `inicia` preenche o estado inicial; `trata` recebe cada mensagem. Se `trata` lancar erro, o ator recomeca com estado novo, ate `reinicios` vezes, e depois para. Nome repetido e erro (quake). Devolve o numero do ator. |
| `ator_acha(s: Atores, nome: obsidian) -> stone` | Numero do ator pelo nome, ou -1. |
| `ator_vivo(s: Atores, id: stone) -> bool` | O ator ainda atende? |
| `ator_envia(s: Atores, para: stone, tipo: obsidian, corpo: obsidian, de: stone = -1) -> void` | Envia uma mensagem de fora do sistema. Pode ser chamada de outra plume. |
| `ator_manda(c: AtorCtx, para: stone, tipo: obsidian, corpo: obsidian) -> void` | Dentro de `trata`: envia para outro ator em nome deste. |
| `ator_responde(c: AtorCtx, tipo: obsidian, corpo: obsidian) -> void` | Dentro de `trata`: responde a quem enviou. Mensagem de fora do sistema nao tem para quem responder, e nada acontece. |
| `ator_para(s: Atores, id: stone) -> void` | Dentro ou fora de `trata`: encerra um ator. As mensagens que faltavam vao para `mortas`. |
| `atores_roda(s: Atores, max: stone = 0) -> stone` | Trata mensagens ate a fila esvaziar ou chegar a `max` (0 = sem limite). Devolve quantas tratou. Falhas e mensagens sem dono ficam em s.mortas. |
| `ator_estado(s: Atores, id: stone, chave: obsidian) -> obsidian` | Estado de um ator, para testes e depuracao. |

Tipos:

```ofs
monolith AtorMsg { de: stone  para: stone  tipo: obsidian  corpo: obsidian }
monolith Ator { nome: obsidian  trata: vein(AtorCtx) -> void  inicia: vein(Map<obsidian, obsidian>) -> void  estado: Map<obsidian, obsidian>  st: Array<stone> }
monolith Atores { lista: Array<Ator>  nomes: Map<obsidian, stone>  fila: Array<AtorMsg>  st: Array<stone>  trava: Clasp  mortas: Array<obsidian> }
monolith AtorCtx { sis: Atores  eu: stone  de: stone  tipo: obsidian  corpo: obsidian  estado: Map<obsidian, obsidian> }
```

## O que não faz

- Os atores não rodam em paralelo: `plume` serve para enviar mensagens, e o tratamento é numa thread só. O ganho é de organização, não de velocidade.
- Só `ator_envia` pode ser chamada de outra plume. Criar, parar e rodar atores, não.
- Estado e mensagens são texto e valem só dentro do processo.

Limites de desempenho e concorrência:

- shortcut: um tratador por vez, e um ator que demora segura os outros, usar uma plume por ator quando houver carga que justifique perder a ordem fixa.
- shortcut: a fila não tem tamanho máximo, limitar quando quem envia for mais rápido que `atores_roda`.

## Estado

0.1.0, canal beta, ainda não publicado no Quarry. Testado no Linux com o `ofs` 3.0.27, em `ofs run` e em binário do `ofs build`.

Decisões de desenho em [docs/adr/0001-desenho.md](docs/adr/0001-desenho.md).

## Testes

```bash
bash pacotes/atores/tests/run.sh
```

## Dependências

Nenhum outro pacote.
