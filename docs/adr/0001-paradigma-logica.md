# ADR 0001: a linguagem suporta programação em lógica?

Status: aprovado. Pacote: `pacotes/logica/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: tabela de termos em `Array`, trilha para desfazer ligações e `geode` chamada a cada solução.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// unificacao com variaveis ligadas numa tabela, trilha para desfazer e geode para cada solucao
monolith T { tipo: Array<stone>  nome: Array<obsidian>  args: Array<Array<stone>>  liga: Array<stone>  trilha: Array<stone> }
vein novo(t: T, tipo: stone, nome: obsidian, a: Array<stone>) -> stone {
    ofs_array_push(t.tipo, tipo); ofs_array_push(t.nome, nome); ofs_array_push(t.args, a); ofs_array_push(t.liga, -1);
    return ofs_array_len(t.tipo) - 1;
}
vein ve(t: T, x: stone) -> stone { while (t.tipo[x] == 0 && t.liga[x] >= 0) { x = t.liga[x]; } return x; }
vein une(t: T, a: stone, b: stone) -> bool {
    a = ve(t, a); b = ve(t, b);
    if (a == b) { return true; }
    if (t.tipo[a] == 0) { t.liga[a] = b; ofs_array_push(t.trilha, a); return true; }
    if (t.tipo[b] == 0) { return une(t, b, a); }
    forge x: Array<stone> = t.args[a]; forge y: Array<stone> = t.args[b];
    if (t.nome[a] != t.nome[b] || ofs_array_len(x) != ofs_array_len(y)) { return false; }
    forge i: stone = 0;
    while (i < ofs_array_len(x)) { if (!une(t, x[i], y[i])) { return false; } i = i + 1; }
    return true;
}
vein tenta(t: T, meta: stone, fatos: Array<stone>, achou: vein() -> void) -> void {
    forge i: stone = 0;
    while (i < ofs_array_len(fatos)) {
        forge n: stone = ofs_array_len(t.trilha);
        if (une(t, meta, fatos[i])) { achou(); }
        while (ofs_array_len(t.trilha) > n) { t.liga[ofs_array_pop(t.trilha)] = -1; }
        i = i + 1;
    }
}
core main() {
    forge t: T; t.tipo = []; t.nome = []; t.args = []; t.liga = []; t.trilha = [];
    forge nada: Array<stone> = [];
    forge joao: stone = novo(t, 1, "joao", nada); forge ana: stone = novo(t, 1, "ana", nada); forge rui: stone = novo(t, 1, "rui", nada);
    forge f1: stone = novo(t, 1, "pai", [joao, ana]); forge f2: stone = novo(t, 1, "pai", [joao, rui]); forge f3: stone = novo(t, 1, "pai", [ana, rui]);
    forge x: stone = novo(t, 0, "X", nada);
    tenta(t, novo(t, 1, "pai", [joao, x]), [f1, f2, f3], geode () -> void { echo("X = " + t.nome[ve(t, x)]); });
    echo("livre de novo: " + (t.liga[x] == -1));
}
```

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
X = ana
X = rui
livre de novo: true
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/logica/docs/adr/0001-desenho.md).
