# mysql

Conecta no MySQL e no MariaDB sem biblioteca C, com parâmetros `?`, transações e TLS.

## Uso

O exemplo abaixo é `exemplos/uso.ofs`. Precisa de um servidor, então a suíte só confere se ele compila. Em um projeto com o pacote instalado, troque o
`attach` por `attach {mysql}`.

```ofs
attach {F:../lib/mysql.ofs}

core main() {
    forge c: Mysql = mysql_conecta("127.0.0.1", 3306, "loja", "ana", "segredo");
    if (!c.aberta) { quake c.erro; }
    mysql_consulta(c, "INSERT INTO clientes (nome) VALUES (?)", ["José"]);
    forge r: MysqlRes = mysql_consulta(c, "SELECT id, nome FROM clientes WHERE nome = ?", ["José"]);
    if (!r.ok) { quake r.erro; }
    forge i: stone = 0;
    while (i < ofs_array_len(r.linhas)) {
        forge l: Map<obsidian, obsidian> = r.linhas[i];
        echo(l.get("id", ""), " ", l.get("nome", ""));
        i = i + 1;
    }
    mysql_fecha(c);
}
```

## API

| Função | O que faz |
|---|---|
| `mysql_conecta(host: obsidian, porta: stone, banco: obsidian, usuario: obsidian, senha: obsidian, cifrada: bool = false, prazo: stone = 30) -> Mysql` | Conecta e entra. Confira c.aberta. Com `cifrada`, usa TLS e confere o certificado e o nome do host. `prazo` em segundos, para cada leitura. |
| `mysql_fecha(c: Mysql) -> void` | Encerra a conexao. |
| `mysql_consulta(c: Mysql, sql: obsidian, valores: Array<obsidian>) -> MysqlRes` | Roda uma instrucao SQL. Cada "?" recebe um valor, sempre como texto, que o servidor converte para o tipo da coluna. Em LIMIT e OFFSET o MySQL 8 recusa texto: ponha ali o numero no proprio SQL. |
| `mysql_consulta_nulos(c: Mysql, sql: obsidian, valores: Array<obsidian>, nulos: Array<bool>) -> MysqlRes` | Igual a mysql_consulta, mas o valor i vai como NULL se nulos[i] for true. |
| `mysql_transacao(c: Mysql, f: vein() -> bool) -> bool` | Roda `f` em uma transacao: confirma se ela devolver true; desfaz se devolver false ou lancar erro, que continua. Devolve se confirmou. CREATE, ALTER e DROP confirmam sozinhos no MySQL. |

Tipos:

```ofs
monolith Mysql { fd: stone  ssl: *stone  aberta: bool  erro: obsidian  codigo: stone  versao: obsidian  buf: *stone  cap: stone  n: stone  p: stone  seq: stone  estado: stone }
monolith MysqlRes { ok: bool  erro: obsidian  codigo: stone  colunas: Array<obsidian>  linhas: Array<Map<obsidian, obsidian>>  afetadas: stone  ultimo_id: stone }
```

## Limites

- Testado contra um servidor falso, não contra um MySQL ou MariaDB real: experimente no seu servidor antes de usar em produção.
- Senhas `mysql_native_password` e `caching_sha2_password`. Na primeira entrada depois que o MySQL 8 reinicia, a segunda exige TLS.
- O TLS confere o certificado. O certificado que o MySQL gera sozinho é recusado, a menos que a CA esteja em `SSL_CERT_FILE`.
- Todo valor vai e volta como texto. Um byte 0 em BLOB corta o valor: use `HEX()` ou `TO_BASE64()`.
- Em `LIMIT ?`, o MySQL 8 pode recusar o parâmetro.
- Respostas de até 64 MB e comandos de até 16 MB, inteiros na memória.
- Uma consulta por vez em cada conexão.

## Testes

```bash
bash pacotes/mysql/tests/run.sh
```

## Dependências

- `hmac`
