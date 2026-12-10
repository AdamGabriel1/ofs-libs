# OES: linguagem de estilos do OFS

OES (Obsidian Effect Scripts) é a linguagem de estilos, efeitos e animações do ecossistema OFS. Você escreve o código em arquivos `.oes`, e a ferramenta `oesc.ofs` (da distribuição do ofs) transforma as regras em CSS padrão. O navegador consome a folha gerada. O código `.oes` é a fonte de verdade do sistema de design.

Este documento descreve só a parte que o pacote `oes-odl` usa. A referência completa da linguagem está no repositório do ofs, em `docs/OES_REFERENCE.md` (e `docs/en/OES_REFERENCE.md`).

## Extensão

`.oes`

## Sintaxe mínima

```oes
gem primario "#a978ff"
gem superficie "#120d1f"

paint .botao
  fill "$primario"
  ink "#13071f"
  curve "8px"
  transition "transform .2s ease"

veil "(max-width: 700px)"
  paint .grade
    grid-cols "1fr"
```

Este é o arquivo `exemplos/tema.oes` do pacote. Ao compilá-lo, a saída contém, entre outras regras:

```css
--primario:#a978ff;
.botao{background:var(--primario);
@media (max-width: 700px){.grade{grid-template-columns:1fr;}}
```

Os trechos acima são o que os testes do pacote (`tests/test_oes_odl.ofs`) conferem no CSS gerado.

Regras de sintaxe usadas aqui:

- Uma diretiva por linha. Propriedades ficam indentadas dentro do bloco `paint`.
- `gem nome "valor"` define um token. Ele vira variável CSS `--nome`.
- `$nome` no valor de uma propriedade vira `var(--nome)`.
- Uma regra `paint seletor` abre o bloco de estilo do seletor.

## Principais diretivas

| Diretiva | Equivalente CSS | Finalidade |
|---|---|---|
| `gem nome "valor"` | `:root { --nome: valor; }` | Token de design |
| `paint seletor` | `seletor { ... }` | Bloco de estilo para um seletor |
| `fill "valor"` | `background: valor;` | Cor ou imagem de fundo |
| `ink "valor"` | `color: valor;` | Cor do texto |
| `curve "valor"` | `border-radius: valor;` | Arredondamento de bordas |
| `space "valor"` | `gap: valor;` | Espaçamento em layouts flex e grid |
| `edge "valor"` | `border: valor;` | Bordas |
| `flow "valor"` | `display: valor;` | Modo de exibição |
| `grid-cols "valor"` | `grid-template-columns: valor;` | Colunas do grid |
| `grid-rows "valor"` | `grid-template-rows: valor;` | Linhas do grid |
| `type-size "valor"` | `font-size: valor;` | Tamanho da fonte |
| `veil "consulta"` | `@media consulta { ... }` | Responsividade por tela |
| `guard "consulta"` | `@supports consulta { ... }` | Regra condicional por recurso do navegador |
| `strata "nome"` | `@layer nome { ... }` | Camada de cascata |
| `pulse "nome"` | `@keyframes nome { ... }` | Linha do tempo de animação |
| `rise` / `rest` | `from { ... }` / `to { ... }` | Início e fim de uma animação |
| `at50` / `atNN` | `50% { ... }` | Etapa percentual de uma animação |
| `raw "css"` | nenhum | CSS emitido sem alterações |

Também existem as formas tipadas (`gem nome: Color = "..."`) e os blocos com chaves e `end`. Elas estão na referência do ofs.

## Como compilar com o pacote oes-odl

O pacote chama `oesc.ofs` por você. Ele não tem compilador próprio.

```ofs
attach {F:lib/oes_odl.ofs}

core main() {
    forge r: OdlResultado = oes_odl.compila("exemplos/tema.oes", "saida/tema.css");
    if (!r.ok) { echo(r.erro); }
}
```

- `oes_odl.compila(entrada, saida)` devolve `OdlResultado`, com `ok` (bool) e `erro` (texto, vazio quando `ok` é verdadeiro).
- A extensão de `entrada` deve ser `.oes`. Outra extensão retorna erro.
- A pasta de `saida` precisa existir. Se não existir, o resultado é `ok = false`.
- A saída anterior é apagada antes da compilação, para que uma falha não pareça sucesso.
- A ferramenta é procurada em `/usr/share/ofs/tools`, ou na pasta indicada pela variável `OES_ODL_FERRAMENTAS`.
- É preciso ter o binário `ofs` no `PATH`.

Para compilar direto com o ofs, sem o pacote:

```bash
OESC_INPUT=tema.oes OESC_OUTPUT=public/tema.css ofs run ofs/tools/oesc.ofs
```

## Limitações conhecidas

- O compilador não detecta erro de sintaxe no `.oes`. Ele sai com código 0 mesmo com entrada inválida.
- Por isso, `compila` só reporta falha quando a ferramenta sai com código diferente de zero ou quando nenhuma saída é gravada (arquivo ausente ou vazio). Um `.oes` com erro que ainda gera CSS parcial retorna `ok = true`.
- `compila` não valida o CSS gerado. Ele confere só a existência e o tamanho do arquivo de saída.
- Os testes do pacote exigem o binário `ofs` e as ferramentas `oesc.ofs` e `odlc.ofs` instaladas.

## Testes

```bash
bash pacotes/oes-odl/tests/run.sh
```

Veja também [ODL.md](ODL.md) para a linguagem de documentos que é compilada pelo mesmo pacote.
