# nfe

Confere, separa e monta a chave de acesso de documentos fiscais e lê os dados principais do XML da NF-e.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {nfe}`.

```ofs
attach {F:../lib/nfe.ofs}

core main() {
    forge k: obsidian = nfe_chave_monta(35, 2026, 3, "11.222.333/0001-81", 55, 1, 1234, 1, 87654321);
    forge c: NfeChave = nfe_chave_le(k);
    if (!c.ok) { echo(c.erro); return; }
    echo(nfe_uf(c.uf) + " " + c.mes + "/" + c.ano + " nota " + c.numero);    // SP 3/2026 nota 1234
    echo(nfe_chave_formata(k));
}
```

## API

| Função | O que faz |
|---|---|
| `nfe_dv(base: obsidian) -> stone` | Digito verificador dos 43 primeiros caracteres da chave (modulo 11). Letras do CNPJ alfanumerico valem o codigo ASCII menos 48. |
| `nfe_uf(codigo: stone) -> obsidian` | Sigla do estado pelo codigo do IBGE, ou "". |
| `nfe_chave_le(chave: obsidian) -> NfeChave` | Confere e separa a chave de 44 caracteres. Espacos sao ignorados. `documento` e o CNPJ do emitente ou, com 000 na frente, o CPF. |
| `nfe_chave_monta(uf: stone, ano: stone, mes: stone, documento: obsidian, modelo: stone, serie: stone, numero: stone, emissao: stone, codigo: stone) -> obsidian` | Monta a chave. `modelo`: 55 NF-e, 65 NFC-e, 57 CT-e. `emissao`: 1 normal. `codigo` e o numero aleatorio de ate 8 digitos da nota. "" se algo for invalido. |
| `nfe_chave_formata(chave: obsidian) -> obsidian` | Chave em grupos de 4, como no DANFE. |
| `nfe_le(texto: obsidian) -> Nfe` | Le o XML de uma NF-e ou NFC-e, com ou sem o protocolo (nfeProc ou NFe). Confere se a chave e valida e se bate com o numero, a serie e o emitente. `situacao` e o cStat do protocolo ("100" = autorizada), "" se nao houver. |

Tipos:

```ofs
monolith NfeChave { ok: bool  erro: obsidian  uf: stone  ano: stone  mes: stone  documento: obsidian  modelo: obsidian  serie: stone  numero: stone  emissao: stone  codigo: obsidian }
monolith NfeItem { codigo: obsidian  descricao: obsidian  ncm: obsidian  cfop: obsidian  unidade: obsidian  quantidade: obsidian  unitario: obsidian  total: obsidian }
monolith Nfe { ok: bool  erro: obsidian  chave: obsidian  numero: obsidian  serie: obsidian  emissao: obsidian  natureza: obsidian  emitente: obsidian  emitente_doc: obsidian  destinatario: obsidian  destinatario_doc: obsidian  total: obsidian  protocolo: obsidian  situacao: obsidian  itens: Array<NfeItem> }
```

## Limites

- **Não confere a assinatura digital** e não consulta a SEFAZ: um XML lido com sucesso pode ser falso.
- Não emite nota. Impostos por item não são lidos.
- O pacote `xml` recusa CDATA e entidades numéricas (`&#186;`): notas que as usem dão erro.

## Testes

```bash
bash pacotes/nfe/tests/run.sh
```

## Dependências

Pacotes: `docs-br`, `xml`.
