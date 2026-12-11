# migra

Migracoes versionadas para sqlite, cada uma em transacao

- Código: `lib/`. Entrada: `lib/migra.ofs`.
- Testes: `bash pacotes/migra/tests/run.sh`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-migra-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Uso

```
attach {F:lib/migra.ofs}

core main() {
    forge db: *stone = sqlite.open("app.db");
    forge m: Array<obsidian> = [];
    ofs_array_push(m, "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT)");   // versao 1
    ofs_array_push(m, "CREATE TABLE pedidos (id INTEGER PRIMARY KEY, usuario INTEGER)"); // versao 2
    forge r: MigraRes = migra_aplica(db, m);
    if (!r.ok) { echo(r.erro); }   // r.aplicadas: quantas rodaram nesta chamada
    sqlite.close(db);
}
```

Versão N é o item N (1-based) do array. Já aplicadas (`migra_historico`) são puladas. Para acrescentar uma migração, adicione ao fim do array: nunca altere ou reordene os itens existentes.
