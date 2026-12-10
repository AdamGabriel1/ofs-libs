# migra

Migracoes versionadas para sqlite, cada uma em transacao.

- Código: `lib/`. Entrada: `lib/migra.ofs`.
- Testes: `bash pacotes/migra/tests/run.sh`.
- Estado: beta, versão 0.2.0 (ainda não publicada no Quarry).
- Licença: Apache 2.0 (`LICENSE`).

## Uso com só `up` (API da 0.1.0, mantida)

```
attach {F:lib/migra.ofs}
forge m: Array<obsidian> = [];
ofs_array_push(m, "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT)");
forge r: MigraRes = migra_aplica(db, m);   // r.ok, r.aplicadas, r.erro
forge v: stone = migra_atual(db);          // maior versao aplicada
```

Versão N é o item N (1-based). Versões já aplicadas são puladas.

## Migracoes com `up` e `down` (0.2.0)

`Migracao { versao: stone  up: obsidian  down: obsidian }`. `down` vazio significa "sem reversão".

```
forge ms: Array<Migracao> = [];
forge mg: Migracao;
mg.versao = 1; mg.up = "CREATE TABLE t (x INTEGER)"; mg.down = "DROP TABLE t";
ofs_array_push(ms, mg);

forge l: MigraListaRes = migra_lista(db, ms);        // l.itens: um MigraItem por migracao, na mesma ordem
forge it: MigraItem = ofs_array_get(l.itens, 0);     // it.aplicada, it.aplicada_em
forge rv: MigraRes = migra_reverte(db, ms, 0);       // reverte as versoes acima de 0
```

- `migra_reverte(db, migracoes, alvo)` reverte da maior para a menor versão acima de `alvo`, cada uma em transação, e apaga a linha do histórico. Antes de mexer em qualquer uma, confere que todas têm `down` e que cada versão aplicada está definida em `migracoes`. Se algo faltar, devolve `ok = false` e o banco fica como estava. `alvo` acima da versão atual não faz nada. `alvo` negativo é erro.
- `migra_lista(db, migracoes)` devolve `MigraListaRes { ok, itens, erro }`. Cada `MigraItem { versao, aplicada, aplicada_em }` diz se a versão está no histórico e quando foi aplicada (`datetime('now')` do sqlite, UTC). Versões aplicadas antes da 0.2.0 aparecem com `aplicada = true` e `aplicada_em = ""`.
- Para aplicar uma lista de `Migracao`, extraia os `up` para um `Array<obsidian>` e use `migra_aplica`.

## Histórico

A tabela `migra_historico` ganhou a coluna `aplicada_em TEXT`. Bancos criados pela 0.1.0 recebem a coluna com `ALTER TABLE` na primeira chamada a `migra_atual`, `migra_aplica`, `migra_reverte` ou `migra_lista`. As linhas antigas continuam, com data vazia.

## Limites

- Sem lock entre processos: use um processo por banco.
- Sem genéricos: `Migracao` é o único tipo de migração com `down`.
