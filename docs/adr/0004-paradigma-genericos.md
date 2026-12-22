# ADR 0004: a linguagem suporta genéricos?

Status: aprovado. Pacote: `pacotes/genericos/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: `monolith` e `vein` com um e dois parâmetros de tipo, instanciados com `monolith`, `obsidian` e `crystal`, e comparação guardada em campo.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// monolith e vein genericos com tres tipos, dois parametros e uma funcao de ordem guardada
monolith Par<A, B> { a: A  b: B }
monolith Heap<T> { itens: Array<T>  antes: vein(T, T) -> bool }
monolith Item { nome: obsidian  p: stone }
vein par<A, B>(a: A, b: B) -> Par<A, B> { forge p: Par<A, B>; p.a = a; p.b = b; return p; }
vein heap<T>(f: vein(T, T) -> bool) -> Heap<T> { forge h: Heap<T>; h.itens = []; h.antes = f; return h; }
vein primeiro<T>(h: Heap<T>) -> T {
    forge f: vein(T, T) -> bool = h.antes; forge m: T = h.itens[0]; forge i: stone = 1;
    while (i < ofs_array_len(h.itens)) { if (f(h.itens[i], m)) { m = h.itens[i]; } i = i + 1; }
    return m;
}
vein item(n: obsidian, p: stone) -> Item { forge i: Item; i.nome = n; i.p = p; return i; }
core main() {
    forge h: Heap<Item> = heap<Item>(geode (a: Item, b: Item) -> bool { return a.p < b.p; });
    ofs_array_push(h.itens, item("b", 2)); ofs_array_push(h.itens, item("a", 1));
    echo("monolith " + primeiro<Item>(h).nome);
    forge s: Heap<obsidian> = heap<obsidian>(geode (a: obsidian, b: obsidian) -> bool { return ofs_str_len(a) < ofs_str_len(b); });
    ofs_array_push(s.itens, "longo"); ofs_array_push(s.itens, "oi");
    echo("texto " + primeiro<obsidian>(s));
    forge c: Heap<crystal> = heap<crystal>(geode (a: crystal, b: crystal) -> bool { return a < b; });
    ofs_array_push(c.itens, 2.5); ofs_array_push(c.itens, 1.5);
    echo("crystal " + primeiro<crystal>(c));
    forge p: Par<obsidian, crystal> = par<obsidian, crystal>("x", 0.5);
    echo("par " + p.a + " " + p.b);
}
```

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
monolith a
texto oi
crystal 1.5
par x 0.5
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/genericos/docs/adr/0001-desenho.md).
