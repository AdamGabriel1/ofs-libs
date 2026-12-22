# ADR 0002: a linguagem suporta atores?

Status: aprovado. Pacote: `pacotes/atores/`. Data: 2026-12-22.

## Pergunta

O `ofs build` recusa código que o `ofs run` aceita, então só o build vale como prova. O paradigma precisa de: `plume` para enviar em paralelo, `Clasp` para proteger a caixa, `vein` guardada em `monolith` e `tremor` em volta do tratador.

## Evidência

Protótipo compilado com o `ofs` 3.0.27:

```ofs
// caixa compartilhada com clasp, escrita por duas plumes; o tratador e um vein guardado em monolith
attach {conduit}
monolith Caixa { fila: Array<obsidian>  trava: Clasp  trata: vein(obsidian) -> void }
vein envia(c: Caixa, m: obsidian) -> void { c.trava.lock(); ofs_array_push(c.fila, m); c.trava.unlock(); }
core main() {
    forge n: Array<stone> = [0];
    forge c: Caixa; c.fila = []; c.trava = clasp.new();
    c.trata = geode (m: obsidian) -> void { if (m == "ruim") { quake "falhou"; } n[0] = n[0] + ofs_obsidian_to_stone(m); };
    forge a: plume = plume(geode () -> void { forge i: stone = 0; while (i < 1000) { envia(c, "1"); i = i + 1; } });
    forge b: plume = plume(geode () -> void { forge i: stone = 0; while (i < 1000) { envia(c, "2"); i = i + 1; } });
    a.join(); b.join();
    envia(c, "ruim");
    forge falhas: stone = 0;
    forge i: stone = 0;
    while (i < ofs_array_len(c.fila)) {
        forge f: vein(obsidian) -> void = c.trata;
        tremor { f(c.fila[i]); } catch (e) { falhas = falhas + 1; }
        i = i + 1;
    }
    echo("mensagens " + ofs_array_len(c.fila) + " soma " + n[0] + " falhas " + falhas);
}
```

```console
$ ofs build prototipo.ofs -o prototipo   # exit 0
$ ./prototipo                            # exit 0, mesma saída do ofs run
mensagens 2001 soma 3000 falhas 1
```

A suíte do pacote também foi compilada com `ofs build`, e o binário passou em todos os testes.

O protótipo foi rodado depois de uma primeira versão do pacote já existir, não antes.

## Decisão

Suportado. O pacote foi feito, com as decisões em [seu próprio ADR](../../pacotes/atores/docs/adr/0001-desenho.md).
