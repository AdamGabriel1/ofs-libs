# boleto

Lê, confere e monta a linha digitável e o código de barras de boletos bancários e de contas de arrecadação (água, luz, tributos).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {boleto}`.

```ofs
attach {chrono}
attach {F:../lib/boleto.ofs}

core main() {
    forge b: Boleto = boleto_le("00190.50095 40144.816069 06809.350314 3 37370000000100");
    if (!b.ok) { echo(b.erro); return; }
    echo(b.banco);      // 001
    echo(b.valor);      // 100 (centavos)
    echo(b.barras);     // 00193373700000001000500940144816060680935031
    echo(boleto_vencimento(b.fator, chrono.make_utc(2008, 1, 10, 0, 0, 0)));    // 2007-12-31
}
```

## API

| Função | O que faz |
|---|---|
| `boleto_mod10(d: obsidian) -> stone` | Digito verificador modulo 10 (pesos 2 e 1 a partir da direita, somando os algarismos). |
| `boleto_mod11(d: obsidian) -> stone` | Digito verificador geral do boleto bancario (modulo 11; 0, 10 e 11 viram 1). |
| `boleto_le(texto: obsidian) -> Boleto` | Le a linha digitavel (47 ou 48 digitos) ou o codigo de barras (44). Pontos, espacos e hifens sao ignorados. |
| `boleto_monta(banco: obsidian, fator: stone, valor: stone, livre: obsidian) -> Boleto` | Monta um boleto bancario: `banco` com 3 digitos, fator de vencimento (0 = sem vencimento), valor em centavos (0 = sem valor) e campo livre de 25 digitos, definido por cada banco. |
| `boleto_fator(ano: stone, mes: stone, dia: stone) -> stone` | Fator de vencimento de uma data. Conta dias desde 07/10/1997 e, a partir de 22/02/2025, recomeca em 1000 a cada 9000 dias. -1 antes de 03/07/2000 (fator 1000). |
| `boleto_vencimento(fator: stone, agora: stone) -> obsidian` | Vencimento "AAAA-MM-DD" do fator. O fator se repete a cada 9000 dias, entao vale a data mais proxima de `agora` (segundos Unix). "" se o fator for menor que 1000. |
| `boleto_formata(b: Boleto) -> obsidian` | Linha digitavel com pontos e espacos, como vem impressa. "" se o boleto nao for valido. |

Tipos:

```ofs
monolith Boleto { ok: bool  erro: obsidian  tipo: obsidian  barras: obsidian  linha: obsidian  banco: obsidian  valor: stone  fator: stone  livre: obsidian }
```

## Limites

- Não registra boleto nem consulta banco: número válido não quer dizer boleto existente ou em aberto.
- O campo livre depende de cada banco e não é interpretado.
- O fator de vencimento se repete a cada 9000 dias; vale a data mais próxima do dia informado.

## Testes

```bash
bash pacotes/boleto/tests/run.sh
```

## Dependências

Nenhum outro pacote.
