# sped

Lê e monta arquivos do SPED (EFD, ECD, ECF). Na escrita, calcula os encerramentos de bloco e o bloco 9; na leitura, confere as contagens.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {sped}`.

```ofs
attach {F:../lib/sped.ofs}

core main() {
    forge regs: Array<SpedReg> = [];
    ofs_array_push(regs, sped_reg(["0000", "017", "0", "01012024", "31012024", "EMPRESA LTDA"]));
    ofs_array_push(regs, sped_reg(["0001", "1"]));
    forge texto: obsidian = sped_monta(regs);
    echo(texto);
    echo(ofs_array_len(sped_confere(sped_le(texto).registros)));    // 0 problemas
}
```

## API

| Função | O que faz |
|---|---|
| `sped_reg(campos: Array<obsidian>) -> SpedReg` | Registro a partir dos campos, comecando pelo nome. |
| `sped_campo(r: SpedReg, n: stone) -> obsidian` | Campo `n` do registro pela numeracao do guia pratico (01 e o nome). "" se nao existir. |
| `sped_le(texto: obsidian) -> SpedRes` | Le o arquivo ate o registro 9999; o que vem depois (assinatura digital) e ignorado. Nao confere as contagens: use sped_confere. |
| `sped_monta(regs: Array<SpedReg>) -> obsidian` | Texto do arquivo. Passe os registros na ordem, com a abertura de cada bloco (0001, C001...) e sem os encerramentos (x990) nem o bloco 9, que sao calculados aqui. Campo com | ou quebra de linha, registro de encerramento e bloco repetido sao erros de programa. |
| `sped_confere(regs: Array<SpedReg>) -> Array<obsidian>` | Confere as contagens de um arquivo lido: encerramentos de bloco, linhas 9900 e total. Devolve a lista de problemas; vazia se tudo bate. |

Tipos:

```ofs
monolith SpedReg { linha: stone  campos: Array<obsidian> }
monolith SpedRes { ok: bool  erro: obsidian  linha: stone  registros: Array<SpedReg> }
```

## Limites

- Não conhece os campos de cada registro: valide o arquivo no PVA da Receita.
- Os arquivos oficiais são ISO-8859-1; o pacote grava os bytes que receber.
- Alguns leiautes têm registros extras de abertura no bloco 9; o pacote gera o mínimo comum.

## Testes

```bash
bash pacotes/sped/tests/run.sh
```

## Dependências

Nenhum outro pacote.
