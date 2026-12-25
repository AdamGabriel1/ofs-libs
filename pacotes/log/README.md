# log

Logger com niveis, texto ou JSON, campos e redacao de sensiveis

- Código: `lib/`. Entrada: `lib/log.ofs`.
- Testes: `bash pacotes/log/tests/run.sh`.
- Ferramenta: `ofs run pacotes/log/tools/logsum.ofs < app.log [nivel]` resume um arquivo de log no modo texto.
- Limites: estado global (um logger por processo); a saida vai para stdout (`echo`), sem arquivos nem rotacao.

## Comportamento

- `chaves` e `valores` de tamanhos diferentes: `log_formata` devolve `""` e `log_emite` nao imprime (devolve `false`).
- Modo texto: quebras de linha (`\n`, `\r`, `\t`) em `msg`, chave e valor saem escapadas (`\n` literal) e outros controles viram espaco, igual ao modo JSON. Uma entrada nunca gera mais de uma linha.
- Redacao de sensiveis: `log_sensivel(nome)` faz comparacao sem diferenciar maiusculas (`senha`, `Senha` e `SENHA` valem o mesmo) e nao duplica nomes.
- A mensagem (`msg`) nao e redigida. Nao coloque segredos nela; so os valores de campos marcados sao trocados por `***`.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-log-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).

## Redação

A redação é por nome de campo (sem diferenciar maiúsculas): `senha` não cobre `senha_nova`. Marque cada nome que carrega segredo.
