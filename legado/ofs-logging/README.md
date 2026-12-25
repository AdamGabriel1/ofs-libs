# ofs-logging

Fase 1: utilitário real, logging estruturado e testes com propriedades, tudo em OFS.

> **Sobreposição:** o pacote publicado `log` (`ofs-libs/pacotes/log`, Quarry 0.1.0 beta) cobre o mesmo domínio com API diferente (níveis, modo JSON, redação de campos sensíveis, testes no catálogo). Ele é o **canônico** para novos usos. Este repositório (`ofslog`) continua disponível sem mudança de API; não há migração automática.

## Conteúdo

| Caminho | O que é |
|---------|---------|
| `lib/ofslog.ofs` | Logging estruturado: níveis (DEBUG, INFO, WARN, ERROR), filtro por nível, linhas `ts NIVEL "mensagem" chave=valor` e leitura do nível de uma linha. |
| `lib/ofsprop.ofs` | Testes com propriedades: semente fixa, geradores de inteiro e texto, contagem de casos e falhas. Sem shrinking ainda. |
| `tools/logsum.ofs` | Utilitário: lê logs no formato do ofslog pela entrada padrão, conta por nível e, com um argumento de nível (ex.: `WARN`), imprime as linhas a partir dele. |
| `tests/` | Testes de propriedades (`test_ofslog.ofs`), teste do utilitário (`test_logsum.sh`) e a suíte `run.sh`. |

## Uso

```bash
set -a; . ~/.local/bin/ofs.env; set +a      # se o `ofs` do PATH não achar o ofscc
ofs run tools/logsum.ofs < app.log           # resumo por nível
ofs run tools/logsum.ofs WARN < app.log      # resumo + linhas WARN e ERROR
```

```ofs
attach {F:lib/ofslog.ofs}
core main() {
    ofslog.set_level(ofslog.WARN);
    ofslog.emit(ofslog.ERROR, "2026-12-04T10:00:00", "falhou", ofslog.field("codigo", "500"));
}
```

## Testes

```bash
bash tests/run.sh
```

Última execução: `test_ofslog` com 313 casos e 0 falhas; `test_logsum` e `test_logexport` iguais ao esperado.

## Limitações

- A saída vai para a saída padrão (`echo`). Não há escrita em arquivo nem stderr ainda.
- Mensagens com quebra de linha quebram o formato de uma linha por registro.
- `ofsprop` não faz shrinking: mostra o primeiro caso que falhou, não o menor.
- O `process.args()` é usado só para o argumento de nível do `logsum`.

## Licença

Apache-2.0 (texto integral em `LICENSE`).
