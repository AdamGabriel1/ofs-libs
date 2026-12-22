# crc

Somas cíclicas CRC-8, CRC-16 e CRC-32 em doze configurações conhecidas, com cálculo em partes e parâmetros próprios (modelo Rocksoft).

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {crc}`.

```ofs
attach {F:../lib/crc.ofs}

core main() {
    echo(crc_texto("CRC-32", "123456789"));              // 3421780262
    forge c: Crc = crc_novo("CRC-16/MODBUS");
    crc_soma(c, [1, 3, 0, 0, 0, 10]);
    echo(crc_hex(c));                                     // CDC5
}
```

## API

| Função | O que faz |
|---|---|
| `crc_nomes() -> Array<obsidian>` | Nomes das configuracoes disponiveis. |
| `crc_param(largura: stone, poli: stone, inicio: stone, refletido: bool, xor: stone) -> Crc` | Calculo com parametros proprios (modelo Rocksoft): largura 8 a 32, polinomio na forma normal, inicio, entrada e saida refletidas juntas, e xor final. ok=false com largura fora da faixa. |
| `crc_novo(nome: obsidian) -> Crc` | Comeca um calculo pelo nome da configuracao. ok=false se o nome nao existir. |
| `crc_soma(c: Crc, bytes: Array<stone>) -> void { cycle (b in bytes)` | Acrescenta bytes (0..255) ao calculo. Pode ser chamada varias vezes. |
| `crc_soma_texto(c: Crc, s: obsidian) -> void` | Acrescenta os bytes de um texto ao calculo. |
| `crc_valor(c: Crc) -> stone` | Resultado do que ja foi somado. Nao encerra o calculo. |
| `crc_hex(c: Crc) -> obsidian` | Resultado em hexadecimal maiusculo com a largura certa. |
| `crc_de(nome: obsidian, bytes: Array<stone>) -> stone` | Atalho: CRC de uma lista de bytes. -1 se o nome nao existir. |
| `crc_texto(nome: obsidian, s: obsidian) -> stone` | Atalho: CRC de um texto. -1 se o nome nao existir. |

Tipos:

```ofs
monolith Crc { ok: bool  largura: stone  refletido: bool  xor: stone  mascara: stone  valor: stone  tabela: Array<stone> }
```

## Notas

- Nomes: `CRC-8/SMBUS`, `CRC-8/MAXIM`, `CRC-16/ARC`, `CRC-16/MODBUS`, `CRC-16/CCITT-FALSE`, `CRC-16/XMODEM`, `CRC-16/X25`, `CRC-16/KERMIT`, `CRC-32`, `CRC-32C`, `CRC-32/BZIP2`, `CRC-32/MPEG-2`.
- Cada `crc_novo` monta uma tabela de 256 posições. Reaproveite o objeto quando os dados chegam em partes.

## Limites

- CRC detecta erro acidental. Para detectar alteração proposital use `hmac` ou `blake2` com chave.
- Entrada e saída são refletidas juntas; configurações com reflexão só de um lado não são cobertas, nem larguras acima de 32 bits.

## Testes

```bash
bash pacotes/crc/tests/run.sh
```

## Dependências

Nenhum outro pacote.
