# cnab

Gera o arquivo de remessa de boletos no padrão CNAB 240 da FEBRABAN e lê o retorno do banco em CNAB 240 ou 400.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {cnab}`.

```ofs
attach {F:../lib/cnab.ofs}

core main() {
    forge e: CnabEmpresa;
    e.banco = 1; e.nome_banco = "Banco do Brasil"; e.tipo_inscricao = 2; e.inscricao = "11222333000181"; e.nome = "Padaria São João";
    e.convenio = "1234567"; e.agencia = 1234; e.agencia_dv = "5"; e.conta = 98765; e.conta_dv = "0";
    forge t: CnabTitulo = cnab_titulo("101", "NF 101", "2024-03-01", "2024-03-15", 15050);
    t.inscricao = "52998224725"; t.nome = "José da Silva"; t.endereco = "Rua Um, 10"; t.bairro = "Centro"; t.cep = "01001000"; t.cidade = "São Paulo"; t.uf = "SP";
    forge r: CnabTexto = cnab_remessa(e, [t], 1, "2024-03-01");
    if (!r.ok) { echo(r.erro); }
    echo(ofs_array_len(cnab_linhas(r.texto)));    // 6: dois de abertura, P, Q e dois de fechamento
}
```

## API

| Função | O que faz |
|---|---|
| `cnab_linha(n: stone) -> obsidian` | Linha em branco de `n` posicoes. |
| `cnab_ascii(s: obsidian) -> obsidian` | Texto em maiusculas ASCII, sem acento; o que nao tem equivalente vira espaco. |
| `cnab_poe(linha: obsidian, ini: stone, fim: stone, valor: obsidian) -> obsidian` | Troca as posicoes `ini` a `fim` da linha por `valor`, alinhado a esquerda, em maiusculas sem acento e cortado se nao couber. |
| `cnab_poe_num(linha: obsidian, ini: stone, fim: stone, valor: stone) -> obsidian` | Troca as posicoes `ini` a `fim` por um numero com zeros a esquerda. Numero negativo ou que nao cabe e erro de programa: cortar mudaria o valor. |
| `cnab_campo(linha: obsidian, ini: stone, fim: stone) -> obsidian` | Texto das posicoes `ini` a `fim`, sem espacos nas pontas. "" se a linha for curta. |
| `cnab_num(linha: obsidian, ini: stone, fim: stone) -> stone` | Numero das posicoes `ini` a `fim`; em branco vale 0. -1 se houver algo que nao seja digito ou se passar de 18 algarismos. |
| `cnab_titulo(nosso_numero: obsidian, documento: obsidian, emissao: obsidian, vencimento: obsidian, valor: stone) -> CnabTitulo` | Titulo com os campos opcionais ja preenchidos: carteira 1, especie 2 (duplicata mercantil), sem juros, pagador em branco. Preencha o resto. |
| `cnab_remessa(e: CnabEmpresa, titulos: Array<CnabTitulo>, sequencia: stone, data: obsidian, hora: stone = 0) -> CnabTexto` | Remessa CNAB 240 de entrada de titulos, com os segmentos P e Q. `sequencia` e o numero do arquivo, que nao pode repetir no banco; `data` e o dia da geracao; `hora` em HHMMSS. |
| `cnab_linhas(texto: obsidian) -> Array<obsidian>` | Separa o arquivo em linhas, sem as quebras e sem linhas vazias. |
| `cnab_retorno(texto: obsidian, nosso_ini: stone = 71, nosso_fim: stone = 82) -> CnabRetorno` | Le um retorno de cobranca, CNAB 240 (segmentos T e U) ou CNAB 400; o formato sai do tamanho da linha. O texto precisa ter um byte por caractere, como o banco envia. No CNAB 400 o nosso numero muda de lugar em cada banco: informe as posicoes em `nosso_ini` e `nosso_fim` (71 a 82 no Bradesco, 63 a 70 no Itau). `documento` e o numero dado pela empresa. |

Tipos:

```ofs
monolith CnabEmpresa { banco: stone  nome_banco: obsidian  tipo_inscricao: stone  inscricao: obsidian  nome: obsidian  convenio: obsidian  agencia: stone  agencia_dv: obsidian  conta: stone  conta_dv: obsidian }
monolith CnabTitulo { nosso_numero: obsidian  documento: obsidian  vencimento: obsidian  emissao: obsidian  valor: stone  juros_dia: stone  carteira: stone  especie: stone  tipo_inscricao: stone  inscricao: obsidian  nome: obsidian  endereco: obsidian  bairro: obsidian  cep: obsidian  cidade: obsidian  uf: obsidian }
monolith CnabTexto { ok: bool  erro: obsidian  texto: obsidian }
monolith CnabOcorrencia { movimento: stone  motivo: obsidian  nosso_numero: obsidian  documento: obsidian  vencimento: obsidian  valor: stone  pago: stone  creditado: stone  tarifa: stone  juros: stone  desconto: stone  data: obsidian  data_credito: obsidian }
monolith CnabRetorno { ok: bool  erro: obsidian  linha: stone  formato: stone  banco: stone  ocorrencias: Array<CnabOcorrencia> }
```

## Limites

- Cada banco muda alguns campos do padrão. Compare com o manual, ajuste as linhas com `cnab_poe` e homologue antes de usar.
- Só foi testado com arquivos montados para os testes, sem homologação em banco.
- A remessa só tem entrada de títulos (segmentos P e Q): sem multa, desconto, protesto, baixa ou CNAB 400.
- Pagamentos (segmentos A, B, J) não são cobertos.

## Testes

```bash
bash pacotes/cnab/tests/run.sh
```

## Dependências

Nenhum outro pacote.
