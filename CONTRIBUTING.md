# Contribuir com uma biblioteca

O catálogo é estático e não pede senhas ou tokens. A autenticação, o fork e o pull request acontecem no GitHub; as propostas são revisadas antes de qualquer release assinada.

## Fluxo

1. Crie um fork de `AdamGabriel1/ofs-libs` pelo GitHub e clone o seu fork.
2. Crie `pacotes/<nome>/` com `lib/`, `tests/run.sh`, `ofs.claim`, `README.md` e `LICENSE`.
3. Confira a licença e as dependências. Nenhuma biblioteca pode incluir código de terceiros sem licença compatível e registro em `NOTICE`.
4. Adicione a proposta a `catalogo/nao-registrados.json`, ponha o pacote em uma categoria de `catalogo/categorias.json` e rode `python3 tools/gera_status.py`.
5. Rode `bash pacotes/<nome>/tests/run.sh`, `python3 tools/valida_registro.py` e, quando possível, `bash tests/run_all.sh`.
6. Envie uma branch do seu fork e abra um PR para `main` de `AdamGabriel1/ofs-libs`.

A CI verifica o registro e executa as suítes. Após revisão e merge, a pessoa mantenedora publica e assina a release usando `tools/publica.sh`; a proposta não ganha acesso automático à chave de release.

## Ajuda do catálogo

A página `catalogo/publicar.html` gera um `ofs.claim` e comandos para criar a branch e abrir o PR. Ela não faz login dentro do catálogo e não envia os campos para um servidor.
