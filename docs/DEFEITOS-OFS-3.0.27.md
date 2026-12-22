# Defeitos do `ofs` 3.0.27 encontrados aqui

Encontrados em 2026-12 ao escrever os pacotes novos. São do compilador ou do interpretador, não das bibliotecas.
Falta relatar no repositório da linguagem. Ao atualizar o `ofs`, rode de novo os casos.

## No `ofs run` com a compilação automática (o padrão)

As suítes daqui rodam com `OFS_CRYSTALLIZE=0` e **não veem** estes dois. `OFS_CRYSTALLIZE=0` também é o contorno para quem usa.

1. **O corpo do `catch` não roda** quando o `quake` vem de uma vein já promovida a nativa. O programa segue depois do bloco.

   ```ofs
   vein quente(x: stone) -> stone { return x * 2 + 1; }
   vein joga(m: obsidian) -> void { quake m; }
   core main() {
       forge i: stone = 0; forge s: stone = 0;
       while (i < 3000000) { s = s + quente(i); i = i + 1; }
       tremor { joga("x"); } catch (e) { echo("pego " + e); }   // nao imprime
   }
   ```

   Contorno na biblioteca: presumir a falha antes do `tremor` e marcar o sucesso na última linha dele.

2. **Array vazio preenchido por uma vein promovida volta com ponteiros no lugar dos textos.**

   ```ofs
   vein quente(x: stone) -> stone { return x * 2 + 1; }
   vein enche(l: Array<obsidian>) -> void { ofs_array_push(l, "a" + "b"); }
   core main() {
       forge i: stone = 0; forge s: stone = 0;
       while (i < 3000000) { s = s + quente(i); i = i + 1; }
       forge l: Array<obsidian> = [];
       enche(l); echo("1 " + l[0]);                             // imprime um numero
   }
   ```

   Atinge toda biblioteca que devolve dados por parâmetro (`form-urlencoded`, `cli`, `yaml`...), inclusive as já
   publicadas. Contorno: passar o array com um item e ignorar esse item.

## No binário nativo (`ofs build`)

3. `cycle` sobre `Array` de monolith, de `Array` ou de tipo genérico dá valor errado ou não compila. Contorno: `while` com índice.
4. `m.campo[i] as crystal` reinterpreta os bits em vez de converter. Contorno: guardar em variável antes.
5. Variável local de tipo monolith nunca é `null`. Parâmetro e campo funcionam.
6. Inicializador de `forge` global que chama função não roda. Contorno: criar dentro de `core main`.
7. `(a < 0) != (b < 0)` não compila.
8. `ofs build` ignora `OFS_LINK_LIBS` quando o `llc` está instalado, e os pacotes que usam a `libcrypto` não ligam.
9. **`quake` com parâmetro ou variável local chega sem mensagem no binário.** `tremor { joga(\"a\" + \"b\"); } catch (e) { echo(e); }` imprime vazio quando `joga` faz `quake s` com `s` um parâmetro, e também quando faz `quake t` com `t` local. Com `quake \"\" + s` ou com um texto literal, a mensagem chega. No `ofs run` padrão a mensagem chega nos dois casos.
   Contorno usado nos pacotes: `quake \"\" + variavel`. O `reativo` usa esse contorno desde o PR #40, e o teste dele confere a mensagem nos dois modos.
