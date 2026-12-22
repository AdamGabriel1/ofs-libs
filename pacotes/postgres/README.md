# postgres

Cliente do PostgreSQL escrito em OFS, sem `libpq`: fala o protocolo de rede 3.0. Faz consultas com valores em `$1`, `$2`..., transações e login por SCRAM-SHA-256 ou MD5.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {postgres}`.

```ofs
attach {F:../lib/postgres.ofs}

core main() {
    // troque pelos dados do seu servidor
    forge c: Pg = pg_conecta("127.0.0.1", 5432, "loja", "ana", "senha");
    if (!c.aberta) { echo(c.erro); return; }
    forge r: PgRes = pg_consulta(c, "SELECT id, nome FROM clientes WHERE cidade = $1", ["Recife"]);
    if (!r.ok) { echo(r.codigo + " " + r.erro); }
    forge i: stone = 0;
    while (i < ofs_array_len(r.linhas)) {
        forge l: Map<obsidian, obsidian> = r.linhas[i];
        echo(l.get("id", "") + " " + l.get("nome", ""));
        i = i + 1;
    }
    pg_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `pg_conecta(host: obsidian, porta: stone, banco: obsidian, usuario: obsidian, senha: obsidian, claro: bool = false) -> Pg` | ---- interface ---- Conecta e entra. Confira c.aberta; se false, c.erro diz o motivo. `claro` permite mandar a senha sem protecao, se o servidor pedir. |
| `pg_prazo(c: Pg, segundos: stone) -> void { if (c.aberta)` | Prazo de cada leitura e escrita, em segundos. Se ele estourar no meio de uma consulta, a conexao e fechada. |
| `pg_fecha(c: Pg) -> void` | Encerra a conexao. |
| `pg_consulta(c: Pg, sql: obsidian, valores: Array<obsidian>) -> PgRes` | Executa uma instrucao SQL com valores nos lugares $1, $2... Os valores vao como texto e o servidor converte para o tipo da coluna. |
| `pg_consulta_nulos(c: Pg, sql: obsidian, valores: Array<obsidian>, nulos: Array<bool>) -> PgRes` | Como pg_consulta; onde nulos[i] for true, o valor i vai como NULL. A lista pode ser menor que a de valores. |
| `pg_script(c: Pg, sql: obsidian) -> PgRes` | Executa um texto com varias instrucoes separadas por ";", sem valores, como uma migracao. Devolve o resultado da ultima. Nunca monte esse texto com dados de fora. |
| `pg_transacao(c: Pg, f: vein() -> bool) -> bool` | Executa `f` numa transacao: true confirma; false desfaz; erro lancado desfaz e segue adiante. Devolve se foi confirmada. |

Tipos:

```ofs
monolith Pg { fd: stone  aberta: bool  erro: obsidian  codigo: obsidian  tx: obsidian  buf: *stone  cap: stone  n: stone  servidor: Map<obsidian, obsidian> }
monolith PgRes { ok: bool  erro: obsidian  codigo: obsidian  colunas: Array<obsidian>  linhas: Array<Map<obsidian, obsidian>>  comando: obsidian  afetadas: stone }
monolith PgBuf { p: *stone  cap: stone  n: stone }
monolith PgScram { erro: obsidian  resposta: obsidian  assinatura: obsidian }
```

## Notas

- Coluna NULL não aparece no `Map` da linha: use `has` para distinguir de texto vazio. No SCRAM, o servidor também precisa provar que conhece a senha; sem isso a conexão é recusada.
- Testado contra um servidor falso (`tests/servidor_falso.py`) e o vetor da RFC 7677. **Ainda não foi testado contra um servidor PostgreSQL de verdade.**

## Limites

- **Sem TLS**: dados e consultas passam em claro. Use na mesma máquina, em rede confiável ou por um túnel. Servidores que exigem TLS recusam a conexão.
- Sem `COPY`, cancelamento, `LISTEN` nem socket Unix. O resultado inteiro fica na memória. Duas colunas com o mesmo nome: fica a última.
- A senha com acentos é enviada como está, sem a normalização SASLprep.
- No interpretador sem compilação (`OFS_CRYSTALLIZE=0`), o login SCRAM é lento.

## Testes

```bash
bash pacotes/postgres/tests/run.sh
```

## Dependências

Pacotes: `hmac`.
