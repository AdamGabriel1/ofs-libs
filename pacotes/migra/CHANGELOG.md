# Changelog

## 0.2.1

- Testes com fixture de banco de arquivo no formato da 0.1.0 (historico so com `versao`, tabelas de dados com linhas): nenhuma linha se perde e a segunda chamada nao tenta o `ALTER` de novo.
- README: passo de backup antes da primeira execução em banco de produção.

## 0.2.0

- Nova `Migracao { versao, up, down }` com par up/down por versão.
- `migra_reverte(db, migracoes, alvo)`: reverte em ordem inversa, cada versão em transação, conferindo antes que todas têm `down`.
- `migra_lista(db, migracoes)`: para cada versão, se está aplicada e quando (`MigraListaRes` com `MigraItem`).
- Histórico ganhou a coluna `aplicada_em`; bancos antigos recebem a coluna com `ALTER TABLE`, sem perder linhas.
- API da 0.1.0 continua igual: `migra_aplica(db, Array<obsidian>)`, `migra_atual(db)`, `MigraRes`.

## 0.1.0

- Primeira versão: Migracoes versionadas para sqlite, cada uma em transacao.
