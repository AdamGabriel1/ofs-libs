# migra-cli

Aplica, em ordem, os arquivos `001_nome.sql` de uma pasta num banco SQLite: `ofs run pacotes/migra-cli/migra_cli.ofs -- aplica banco.db migracoes/`. Mostra o que está pendente e cria o próximo arquivo.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {migra_cli}`.

```ofs
attach {F:../lib/migra_cli.ofs}

core main() {
    // na linha de comando: ofs run migra_cli.ofs -- aplica banco.db migracoes/
    forge d: obsidian = fs.temp_dir("migra");
    forge arq: obsidian = migcli_nova(d + "/migracoes", "cria clientes");
    fs.write(arq, "CREATE TABLE clientes (id INTEGER PRIMARY KEY, nome TEXT);");
    migcli_principal(["aplica", d + "/banco.db", d + "/migracoes"]);      // aplicadas: 1 / versao 1 de 1
    fs.remove_all(d);
}
```

## API

| Função | O que faz |
|---|---|
| `migcli_pasta(pasta: obsidian) -> MigPasta` | Arquivos de migracao da pasta, em ordem. ok=false com numero repetido, faltando ou nome fora do padrao. Arquivo que nao termina em .sql e ignorado. |
| `migcli_estado(db: *stone, p: MigPasta) -> MigEstado` | Compara o banco com a pasta: versao atual, total de arquivos e se alguma migracao aplicada mudou ou sumiu. |
| `migcli_aplica(db: *stone, pasta: obsidian, ate: stone = 0) -> MigraRes` | Aplica o que falta, ate a versao `ate` (0 = todas). Cada migracao roda numa transacao; para na primeira que falhar. |
| `migcli_nova(pasta: obsidian, nome: obsidian) -> obsidian` | Cria o proximo arquivo de migracao, vazio e numerado. Devolve o caminho, ou "" se a pasta tiver erro ou o nome nao servir. |
| `migcli_principal(args: Array<obsidian>) -> stone` | Programa inteiro: recebe os argumentos e devolve o codigo de saida (0 certo, 1 erro, 2 uso errado). `estado` sai com 1 se houver erro, nao se houver pendencia. |

Tipos:

```ofs
monolith MigArquivo { versao: stone  nome: obsidian  caminho: obsidian }
monolith MigPasta { ok: bool  erro: obsidian  arquivos: Array<MigArquivo> }
monolith MigEstado { ok: bool  erro: obsidian  atual: stone  total: stone }
```

## Notas

- Difere do pacote `migra`, que recebe as migrações como lista dentro do programa: aqui elas são arquivos, e cada um é conferido por SHA-256.

## Limites

- Não há migração para trás; para desfazer, crie uma nova. Use um processo por banco.
- O arquivo não pode ter `BEGIN` nem `COMMIT`: cada migração já roda numa transação.

## Testes

```bash
bash pacotes/migra-cli/tests/run.sh
```

## Dependências

Pacotes: `migra`, `slug`. SQLite 3 (`libsqlite3`).
