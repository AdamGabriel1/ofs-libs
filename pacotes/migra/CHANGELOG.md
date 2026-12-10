# Changelog

## 0.2.0

- Nova `Migracao { versao, up, down }` com par up/down por versão.
- `migra_reverte(db, migracoes, alvo)`: reverte em ordem inversa, cada versão em transação, conferindo antes que todas têm `down`.
- `migra_lista(db, migracoes)`: para cada versão, se está aplicada e quando (`MigraListaRes` com `MigraItem`).
- Histórico ganhou a coluna `aplicada_em`; bancos antigos recebem a coluna com `ALTER TABLE`, sem perder linhas.
- API da 0.1.0 continua igual: `migra_aplica(db, Array<obsidian>)`, `migra_atual(db)`, `MigraRes`.

## 0.1.0

- Primeira versão: Migracoes versionadas para sqlite, cada uma em transacao.
