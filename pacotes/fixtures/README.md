# fixtures

Carrega dados de teste — texto e bytes — de uma pasta padrão (`fixtures` no
diretório dos testes, trocável). Confere existência registrando no `ofstest`.

Depende de `ofstest` (PASS/FAIL) e `caminho` (nome seguro).

## Uso

```ofs
attach {F:caminho/para/fixtures/lib/fixtures.ofs}

fix_pasta("fixtures");                  // default: "fixtures"

forge texto: obsidian = fix_carregar("entrada.txt");
forge b: FixBytes = fix_carregar_bytes("payload.bin");
if (b.ok) { /* b.bytes: Array<stone> 0..255 */ }
if (!fix_validar_existencia("entrada.txt")) { /* FAIL registrado */ }
```

## API

| Função | Saída |
|---|---|
| `fix_pasta(pasta)` | define a pasta das fixtures |
| `fix_carregar(nome)` | conteúdo como texto ("" se ausente/inválido) |
| `fix_carregar_texto(nome)` | idem, forma explícita |
| `fix_carregar_bytes(nome)` | `FixBytes { ok, erro, bytes }` |
| `fix_existe(nome)` | `bool` silencioso |
| `fix_validar_existencia(nome)` | `bool` + registro no ofstest |

Nome relativo à pasta: subpastas valem (`sub/a.txt`); `..`, barra no início,
barra dobrada e nome vazio são recusados.

## Bytes e o byte 0

O runtime lê arquivo como texto (`fs.read` → `obsidian`, terminado em NUL):
um binário com byte 0 não atravessa. O pacote **detecta** o caso comparando o
tamanho do arquivo no disco (`fs.size`) com o que coube no texto, e devolve
`ok=false` com a explicação — nada de leitura silenciosa pela metade. Para
binários de teste, use arquivos sem byte 0.

## Testes

```
bash pacotes/fixtures/tests/run.sh
```

28 checagens: texto (multiline, UTF-8, vazio), bytes (valores 1, 2, 255, 254,
quantidades), byte 0 detectado e explicado, inexistente, nomes com subpasta,
nomes inválidos (`..`, `//`, vazio), pasta configurável e limpeza. A fixture
(inclusive o arquivo com NUL) é montada pelo `run.sh`.

## O que não faz

- Não cria banco nem controla serviços externos — só carrega arquivos.
- Não parseia: quem quer estrutura parseia o texto (json, ini, msgpack).
- Não escreve fixtures (só lê); sem geração automática de massa de dados.
- Binário com byte 0 é recusado (limitação de runtime, documentada acima).
- Sem cache: cada carregar relê o arquivo.

## Dependências

- `ofstest` ^0.1.0 — o registro PASS/FAIL da conferência de existência.
- `caminho` ^0.1.0 — juntar pasta e nome como texto.
