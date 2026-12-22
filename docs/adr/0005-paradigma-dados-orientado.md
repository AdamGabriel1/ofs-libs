# ADR 0005: a linguagem suporta orientação a dados (ECS)?

Status: aprovado. Pacote: `pacotes/dados-orientado/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: uma coluna `Array<T>` por componente, índice por entidade, número com geração nos bits altos e sistema passado como `geode`.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// colunas tipadas (Array por componente), indice esparso por entidade e sistema como geode
monolith Col<T> { dados: Array<T>  donos: Array<stone> onde: Array<stone> }
monolith Pos { x: stone  y: stone }
vein col<T>() -> Col<T> { forge c: Col<T>; c.dados = []; c.donos = []; c.onde = []; return c; }
vein pos(x: stone, y: stone) -> Pos { forge p: Pos; p.x = x; p.y = y; return p; }
vein poe<T>(c: Col<T>, e: stone, v: T) -> void {
    while (ofs_array_len(c.onde) <= e) { ofs_array_push(c.onde, -1); }
    c.onde[e] = ofs_array_len(c.dados); ofs_array_push(c.dados, v); ofs_array_push(c.donos, e);
}
vein tem<T>(c: Col<T>, e: stone) -> bool { return e < ofs_array_len(c.onde) && c.onde[e] >= 0; }
vein muda<T>(c: Col<T>, f: vein(stone, T) -> T) -> void { forge i: stone = 0; while (i < ofs_array_len(c.dados)) { forge v: T = f(c.donos[i], c.dados[i]); c.dados[i] = v; i = i + 1; } }
core main() {
    forge p: Col<Pos> = col<Pos>(); forge v: Col<stone> = col<stone>();
    poe<Pos>(p, 0, pos(1, 1)); poe<Pos>(p, 3, pos(5, 5)); poe<stone>(v, 3, 10);
    muda<Pos>(p, geode (e: stone, q: Pos) -> Pos { if (!tem<stone>(v, e)) { return q; } return pos(q.x + v.dados[v.onde[e]], q.y); });
    forge a: Pos = p.dados[0]; forge b: Pos = p.dados[1];
    echo("parado " + a.x + " movido " + b.x);
    // numero de entidade: geracao nos bits altos
    forge e: stone = (7 << 32) | 3;
    echo("geracao " + (e >> 32) + " posicao " + (e & 4294967295));
}
```

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
parado 1 movido 15
geracao 7 posicao 3
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/dados-orientado/docs/adr/0001-desenho.md).
