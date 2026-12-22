# ADR 0003: a linguagem suporta reativo?

Status: aprovado. Pacote: `pacotes/reativo/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: `monolith` genérico com `geode` guardada e entrega de avisos pelo pacote `eventos`.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// grafo generico com geodes guardadas e aviso entregue pelo pacote eventos
attach {F:pacotes/eventos/lib/eventos.ofs}
monolith No<T> { valor: Array<T>  calcula: vein(T) -> T  avisa: Array<vein(T) -> void> }
vein no<T>(v: T, f: vein(T) -> T) -> No<T> { forge n: No<T>; n.valor = [f(v)]; n.calcula = f; n.avisa = []; return n; }
vein observa<T>(b: Barramento, n: No<T>, f: vein(T) -> void) -> void { ofs_array_push(n.avisa, f); evento_assina(b, "no", "" + (ofs_array_len(n.avisa) - 1)); }
vein poe<T>(b: Barramento, n: No<T>, v: T) -> stone {
    forge f: vein(T) -> T = n.calcula; n.valor[0] = f(v);
    return evento_emite(b, "no", "", geode (quem: obsidian, m: obsidian) -> void { forge a: vein(T) -> void = n.avisa[ofs_obsidian_to_stone(quem)]; a(n.valor[0]); });
}
core main() {
    forge b: Barramento = evento_novo();
    forge n: No<stone> = no<stone>(1, geode (x: stone) -> stone { return x * 10; });
    observa<stone>(b, n, geode (v: stone) -> void { echo("um " + v); });
    observa<stone>(b, n, geode (v: stone) -> void { echo("dois " + v); });
    echo("avisados " + poe<stone>(b, n, 7));
    forge c: Barramento = evento_novo();
    forge t: No<obsidian> = no<obsidian>("a", geode (x: obsidian) -> obsidian { return x + "!"; });
    observa<obsidian>(c, t, geode (v: obsidian) -> void { echo("texto " + v); });
    poe<obsidian>(c, t, "oi");
}
```

Os caminhos `F:pacotes/` partem da raiz do repositório.

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
um 70
dois 70
avisados 2
texto oi!
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/reativo/docs/adr/0001-desenho.md).
