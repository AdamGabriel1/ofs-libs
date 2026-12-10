# Changelog

## 0.1.1

- Dependência `migra` atualizada de `^0.1.0` para `^0.2.0`. A API usada pelo sqlcli (`migra_aplica`, `migra_atual`, `MigraRes`) tem a mesma assinatura na 0.2.0, então o código não mudou.
- Teste novo: após as migrações, `migra_atual` lê a versão 2 do histórico gravado pelo sqlcli.

## 0.1.0

- Primeira versão: consulta SELECT em sqlite, com migrações via migra.
