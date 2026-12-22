# ADR 0006: a linguagem suporta regras declarativas?

Status: aprovado. Pacote: `pacotes/declarativo-regras/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: fatos em `Map`, regras guardadas como dados e conferência dos fatos pelo pacote `schema`.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// regra como dado (condicao e efeito em geode), encadeamento ate parar, e fatos conferidos pelo schema
attach {map}
attach {F:pacotes/schema/lib/schema.ofs}
monolith Regra { nome: obsidian  quando: vein(Map<obsidian, stone>) -> bool  faz: vein(Map<obsidian, stone>) -> void }
vein regra(n: obsidian, q: vein(Map<obsidian, stone>) -> bool, f: vein(Map<obsidian, stone>) -> void) -> Regra { forge r: Regra; r.nome = n; r.quando = q; r.faz = f; return r; }
core main() {
    forge f: Map<obsidian, stone> = map.new<obsidian, stone>(); f.set("total", 150);
    forge rs: Array<Regra> = [];
    ofs_array_push(rs, regra("frete", geode (m: Map<obsidian, stone>) -> bool { return m.get("ouro", 0) == 1; }, geode (m: Map<obsidian, stone>) -> void { m.set("frete", 0); }));
    ofs_array_push(rs, regra("ouro", geode (m: Map<obsidian, stone>) -> bool { return m.get("total", 0) > 100; }, geode (m: Map<obsidian, stone>) -> void { m.set("ouro", 1); }));
    forge usada: Array<bool> = [false, false];
    forge i: stone = 0;
    while (i < 2) {
        forge r: Regra = rs[i]; forge q: vein(Map<obsidian, stone>) -> bool = r.quando; forge z: vein(Map<obsidian, stone>) -> void = r.faz;
        if (!usada[i] && q(f)) { usada[i] = true; z(f); echo("agiu " + r.nome); i = 0; } else { i = i + 1; }
    }
    forge erros: Array<obsidian> = [""];
    forge ks: Array<obsidian> = f.keys(); forge vs: Array<obsidian> = [];
    cycle (k in ks) { ofs_array_push(vs, "" + f.get(k, 0)); }
    echo("schema " + schema_valida([schema_campo("total", "inteiro", true), schema_campo("ouro", "inteiro", false), schema_campo("cliente", "texto", true)], ks, vs, erros));
    forge j: stone = 1; while (j < ofs_array_len(erros)) { echo(erros[j]); j = j + 1; }
}
```

Os caminhos `F:pacotes/` partem da raiz do repositório.

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
agiu ouro
agiu frete
schema false
frete: campo desconhecido
cliente: obrigatorio ausente
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/declarativo-regras/docs/adr/0001-desenho.md).
