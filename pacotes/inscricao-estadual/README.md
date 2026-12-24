# inscricao-estadual

Confere os dígitos verificadores da inscrição estadual de qualquer UF, com ou sem pontuação. Completa o `docs-br`, que cobre CPF, CNPJ e CEP.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {inscricao_estadual}`.

```ofs
attach {F:../lib/inscricao_estadual.ofs}

core main() {
    echo(ie_valida("SP", "110.042.490.114"));    // true
    echo(ie_valida("SP", "110.042.490.115"));    // false
    echo(ie_valida("MG", "062.307.904/0081"));   // true
}
```

## API

| Função | O que faz |
|---|---|
| `ie_limpa(s: obsidian) -> obsidian` | Tira pontos, tracos, barras e espacos. O P da inscricao de produtor rural de SP fica. |
| `ie_valida(uf: obsidian, ie: obsidian) -> bool` | A inscricao `ie` tem formato e digitos validos na `uf` (sigla)? Aceita com ou sem pontuacao. "ISENTO" nao e inscricao: trate antes. |

## Limites

- Só confere o formato e os dígitos. Se a inscrição existe e está ativa, só a Sefaz ou o Sintegra dizem.
- "ISENTO" não é inscrição: trate antes de chamar.
- As regras de prefixo podem mudar quando uma UF abre uma faixa nova.

## Testes

```bash
bash pacotes/inscricao-estadual/tests/run.sh
```

## Dependências

Nenhum outro pacote.
