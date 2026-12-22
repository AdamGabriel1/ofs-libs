# orm-leve

Descreva a tabela num modelo e grave, busque e apague registros sem escrever SQL. Confere tipos e campos obrigatórios antes de chamar o banco. Usa os pacotes `sqlite` e `sql-construtor`.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {orm_leve}`.

```ofs
attach {F:../lib/orm_leve.ofs}

core main() {
    forge tarefa: OrmModelo = orm_modelo("tarefas");
    orm_campo(tarefa, "titulo", "texto", true);
    orm_campo(tarefa, "feita", "logico");

    forge db: *stone = orm_abre(":memory:");
    if (db == null) { echo("SQLite nao encontrado"); return; }
    orm_cria(db, tarefa);

    forge t: Map<obsidian, obsidian> = map.new<obsidian, obsidian>();
    t.set("titulo", "escrever o README");
    t.set("feita", "0");
    orm_salva(db, tarefa, t);
    echo(t.get("id", ""));                      // 1

    forge q: Sql = orm_todos(tarefa);
    sql_onde(q, "feita", "=", "0");
    echo(ofs_array_len(orm_busca(db, q).linhas));   // 1
    sqlite_fecha(db);
}
```

## API

| Função | O que faz |
|---|---|
| `orm_modelo(tabela: obsidian) -> OrmModelo` | Modelo de uma tabela, so com "id". |
| `orm_campo(m: OrmModelo, nome: obsidian, tipo: obsidian, obrigatorio: bool = false, unico: bool = false) -> void` | Acrescenta um campo. tipo: "texto", "inteiro", "real" ou "logico" (gravado como 0 ou 1). |
| `orm_refere(m: OrmModelo, nome: obsidian, outro: OrmModelo, obrigatorio: bool = false) -> void` | Acrescenta um campo com o id de um registro de outra tabela. O banco recusa id que nao existe e apagar registro ainda referido. |
| `orm_abre(caminho: obsidian) -> *stone` | Abre o banco com as referencias entre tabelas ligadas. null se nao abrir. |
| `orm_sql_tabela(m: OrmModelo) -> obsidian` | SQL que cria a tabela, para conferir ou usar numa migracao. |
| `orm_cria(db: *stone, m: OrmModelo) -> OrmRes` | Cria a tabela se ela nao existir. Nao altera tabela existente: para isso use migracoes. |
| `orm_confere(m: OrmModelo, reg: Map<obsidian, obsidian>, novo: bool = true) -> obsidian` | Confere um registro com o modelo. Devolve "" ou o primeiro problema. `novo` exige os campos obrigatorios. |
| `orm_salva(db: *stone, m: OrmModelo, reg: Map<obsidian, obsidian>) -> OrmRes` | Grava o registro: sem "id" inclui e preenche o id; com "id" muda so os campos presentes. Campo opcional com "" e gravado como NULL. |
| `orm_todos(m: OrmModelo) -> Sql` | Comeca uma consulta na tabela do modelo. Acrescente filtros e ordem com sql_onde, sql_ordena e sql_limita, e passe a orm_busca. |
| `orm_busca(db: *stone, q: Sql) -> OrmRes` | Executa uma consulta montada com orm_todos ou sql_seleciona. NULL chega como "". |
| `orm_acha(db: *stone, m: OrmModelo, id: obsidian) -> OrmRes` | Registro com esse id. ok=false se nao existe. |
| `orm_filhos(db: *stone, m: OrmModelo, campo: obsidian, id: obsidian) -> OrmRes` | Registros de `m` cujo `campo` aponta para `id`, na ordem de criacao. |
| `orm_conta(db: *stone, m: OrmModelo, campo: obsidian = "", valor: obsidian = "") -> stone` | Quantos registros a consulta alcanca, sem contar limite. -1 em erro. |
| `orm_apaga(db: *stone, m: OrmModelo, id: obsidian) -> OrmRes` | Apaga pelo id. ok=false se nao existia ou se outra tabela ainda aponta para ele. |
| `orm_transacao(db: *stone, f: vein() -> bool) -> bool` | Executa `f` numa transacao: true confirma; false desfaz; erro lancado desfaz e segue adiante. Nao pode ser usada dentro de outra. |

Tipos:

```ofs
monolith OrmCampo { nome: obsidian  tipo: obsidian  obrigatorio: bool  unico: bool  refere: obsidian }
monolith OrmModelo { tabela: obsidian  campos: Array<OrmCampo> }
monolith OrmRes { ok: bool  erro: obsidian  linhas: Array<Map<obsidian, obsidian>> }
```

## Limites

- Só SQLite. Um registro é um `Map` de textos, porque a linguagem não lê os campos de um monolith em tempo de execução.
- `orm_cria` não altera uma tabela que já existe: use `migra` ou `migra-cli`. Não carrega registros relacionados sozinho; chame `orm_filhos`.
- NULL e texto vazio não se distinguem na leitura.

## Testes

```bash
bash pacotes/orm-leve/tests/run.sh
```

## Dependências

Pacotes: `sql-construtor`, `sqlite`. SQLite 3 (`libsqlite3`).
