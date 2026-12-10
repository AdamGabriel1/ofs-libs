# oes-odl

Biblioteca que compila arquivos `.oes` (estilos, tokens, responsividade) para CSS e `.odl` (documentos) para HTML5. Não reimplementa os compiladores: chama `oesc.ofs` e `odlc.ofs` da distribuição do ofs.

## Pré-requisitos

- Binário `ofs` no `PATH` (ex.: `/usr/bin/ofs`).
- Ferramentas `oesc.ofs` e `odlc.ofs` instaladas em `/usr/share/ofs/tools`, ou em outra pasta indicada por `OES_ODL_FERRAMENTAS`.

## Uso

```
attach {F:lib/oes_odl.ofs}

core main() {
    forge r: OdlResultado = oes_odl.compila("exemplos/tema.oes", "saida/tema.css");
    if (!r.ok) { echo(r.erro); }
}
```

`compila` decide a ferramenta pela extensão de `entrada`:

| Entrada | Ferramenta | Saída típica |
|---|---|---|
| `.oes` | `oesc.ofs` | folha CSS |
| `.odl` | `odlc.ofs` | documento HTML5 |

`OdlResultado` tem `ok` (bool) e `erro` (mensagem; vazia quando `ok` é verdadeiro).

Erros reportados: arquivo inexistente, extensão diferente de `.oes`/`.odl`, ferramenta não encontrada, e falha de compilação (código de saída diferente de zero ou saída não gravada).

## Documentação

- [docs/OES.md](docs/OES.md): linguagem `.oes` (estilos), diretivas e compilação.
- [docs/ODL.md](docs/ODL.md): linguagem `.odl` (documentos), diretivas e compilação.

## Exemplos

- `exemplos/tema.oes`: tokens `gem`, regra `paint` com `$primario` e media query `veil`.
- `exemplos/documento.odl`: `page`, `skin`, `flow`, `deck`, `stage`, `band`, `title1`, `link`.

## Testes

```
bash pacotes/oes-odl/tests/run.sh
```

## Limites conhecidos

- As ferramentas do ofs saem com código 0 mesmo com erro de sintaxe no fonte; o pacote só detecta a falha quando nenhuma saída é gravada.
