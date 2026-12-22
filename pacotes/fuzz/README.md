# fuzz

Gera entradas de texto por mudanças ao acaso em exemplos válidos, procura uma que quebre a função testada e a encolhe. Usa o pacote `proptest`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {fuzz}`.

```ofs
attach {F:../lib/fuzz.ofs}

// Um leitor com defeito: esquece de conferir se ha algo depois do sinal.
vein le_numero(s: obsidian) -> bool {
    if (s != "" && ofs_str_char_at(s, 0) == 45 && ofs_str_len(s) == 1) { quake "sinal sem numero"; }
    return true;
}

core main() {
    forge r: FuzzRes = fuzz_texto(5000, 1, ["12", "-7"], le_numero);
    if (!r.ok) { echo("quebra com \"" + fuzz_mostra(r.menor) + "\": " + r.erro); }
}
```

## API

| Função | O que faz |
|---|---|
| `fuzz_muda(g: Gerador, s: obsidian, outra: obsidian, max: stone = 4096) -> obsidian` | Uma mudanca ao acaso: apaga, repete, troca, vira um bit, insere um valor de risco ou cruza com `outra`. O resultado nunca passa de `max` bytes. |
| `fuzz_roda(alvo: vein(obsidian) -> bool, s: obsidian) -> obsidian` | Erro lancado por `alvo` com essa entrada, "devolveu false", ou "" se correu bem. |
| `fuzz_encolhe(alvo: vein(obsidian) -> bool, s: obsidian) -> obsidian` | Menor entrada que ainda falha, tirando pedacos de qualquer parte. O erro pode mudar no caminho. |
| `fuzz_texto(vezes: stone, semente: stone, exemplos: Array<obsidian>, alvo: vein(obsidian) -> bool, max: stone = 4096) -> FuzzRes` | Testa os exemplos e depois `vezes` entradas mudadas a partir deles. Para na primeira falha e a encolhe. A mesma `semente` repete a mesma busca; proptest_semente() da uma nova. |
| `fuzz_mostra(s: obsidian) -> obsidian` | Texto seguro para o terminal: bytes fora do ASCII visivel viram \xNN. O resultado pode ser colado num teste. |
| `fuzz_checa(nome: obsidian, vezes: stone, semente: stone, exemplos: Array<obsidian>, alvo: vein(obsidian) -> bool) -> bool` | Para usar numa suite: imprime PASS, ou FAIL com a semente e a menor entrada. Devolve true se passou. |

Tipos:

```ofs
monolith FuzzRes { ok: bool  entrada: obsidian  menor: obsidian  erro: obsidian  rodadas: stone  semente: stone }
```

## Limites

- Não mede cobertura de código: a busca é às cegas e encontra menos do que um fuzzer guiado.
- Só gera texto sem byte NUL. Laço infinito, `ofs_exit` e queda do processo não são capturados; rode sob `timeout`.

## Testes

```bash
bash pacotes/fuzz/tests/run.sh
```

## Dependências

Pacotes: `proptest`.
