# Changelog

## 0.1.2 — 2026-12-25

- Arquivo de migrações com quebra de linha do Windows é aceito.

## 0.1.1 — 2026-12-10

- Alinha o registro às dependências do `ofs.claim`: `migra = ^0.1.0` e `cli = ^0.1.0`. A versão 0.1.0 não as registrava.
- Corrigido: `;` depois de aspa dupla (`"x'y"`) não era detectado pela checagem de consulta; agora aspas simples e duplas são literais distintos. Teste adicionado.
- Pendente: subir a dependência para `migra ^0.2.0` e testar `migra_atual` após as migrações, quando o `migra` 0.2.0 for publicado.

## 0.1.0

- Primeira versão: consulta SELECT em sqlite, com migrações via migra.
