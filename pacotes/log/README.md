# log

Logger com niveis, texto ou JSON, campos e redacao de sensiveis

- Código: `lib/`. Entrada: `lib/log.ofs`.
- Testes: `bash pacotes/log/tests/run.sh`.
- Limites: estado global (um logger por processo); a saida vai para stdout (`echo`), sem arquivos nem rotacao. `chaves` e `valores` devem ter o mesmo tamanho.
- Estado: publicado no Quarry (beta, versão 0.1.0, release `quarry-log-0.1.0`).
- Licença: Apache 2.0 (`LICENSE`).
