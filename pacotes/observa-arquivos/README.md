# observa-arquivos

Lê a data de modificação, o tamanho e o tipo de um arquivo, e avisa o que foi criado, mudado ou apagado numa pasta. Também diz se uma saída está mais velha que as entradas.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {observa_arquivos}`.

```ofs
attach {F:../lib/observa_arquivos.ofs}

attach {fs}

core main() {
    forge d: obsidian = fs.temp_dir("exemplo");
    forge o: Observador = obs_novo(d, geode (caminho: obsidian) -> bool { return caminho != ".git"; });
    fs.write(fs.join(d, "nota.txt"), "oi");
    // num programa de verdade, num laco: obs_espera(o, 60000)
    forge m: Array<ObsMudanca> = obs_espera(o, 1000);
    forge i: stone = 0;
    while (i < ofs_array_len(m)) { echo(m[i].tipo + " " + m[i].caminho); i = i + 1; }     // criado nota.txt
    echo(obs_info(fs.join(d, "nota.txt")).tamanho);                                      // 2
    fs.remove_all(d);
}
```

## API

| Função | O que faz |
|---|---|
| `obs_info(caminho: obsidian) -> ObsInfo` | Dados do arquivo, sem seguir link. ok=false se nao existe ou nao ha permissao. |
| `obs_desatualizado(entradas: Array<obsidian>, saidas: Array<obsidian>) -> bool` | Alguma saida falta ou e mais velha que alguma entrada? Serve para refazer so o necessario. Entrada ausente conta como desatualizada; sem saidas, sempre true. |
| `obs_novo(raiz: obsidian, filtro: vein(obsidian) -> bool, max: stone = 100000) -> Observador` | Comeca a observar um arquivo ou uma pasta e suas subpastas. `filtro` recebe o caminho relativo a raiz e devolve false para ignorar (uma pasta ignorada nao e percorrida). `max` limita os itens vigiados. |
| `obs_mudancas(o: Observador) -> Array<ObsMudanca>` | O que mudou desde a ultima chamada: "criado", "mudado" ou "apagado". O caminho e relativo a raiz ("" quando a raiz e um arquivo). Renomear aparece como apagado e criado. |
| `obs_espera(o: Observador, limite_ms: stone, intervalo_ms: stone = 200) -> Array<ObsMudanca>` | Espera ate algo mudar ou passar `limite_ms`, olhando a cada `intervalo_ms`. Lista vazia = o tempo acabou. |

Tipos:

```ofs
monolith ObsInfo { ok: bool  tipo: obsidian  tamanho: stone  mtime_ns: stone  ctime_ns: stone  inode: stone  modo: stone }
monolith ObsMudanca { tipo: obsidian  caminho: obsidian }
monolith Observador { raiz: obsidian  filtro: vein(obsidian) -> bool  foto: Array<Map<obsidian, obsidian>>  max: stone }
```

## Limites

- Só Linux. Compara fotos da pasta a cada intervalo, então não vê um arquivo criado e apagado entre duas olhadas, e fica lento com muitas dezenas de milhares de arquivos.

## Testes

```bash
bash pacotes/observa-arquivos/tests/run.sh
```

## Dependências

Nenhum outro pacote. Linux 4.11 ou mais novo, com glibc 2.28+ ou musl 1.2.6+ (função `statx`).
