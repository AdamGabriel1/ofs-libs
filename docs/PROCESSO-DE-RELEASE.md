# Processo de release de um pacote

Use esta lista ao publicar um pacote novo ou uma nova versão. Cada passo diz o que conferir antes de seguir.

1. **Código e testes**
   - Alterações em `pacotes/<nome>/`. Nenhum arquivo copiado de terceiros sem entrada no `NOTICE`.
   - `bash pacotes/<nome>/tests/run.sh` passa. Para o ofsweb, rode `bash pacotes/ofsweb/tests/run.sh` com `OFS` apontando para o binário do upstream.
   - `bash tests/run_all.sh` passa (o mesmo que a CI roda no job `suites`).

2. **Versão e metadados**
   - `pacotes/<nome>/ofs.claim`: `version`, `main`, `license` e `[deps]` atualizados.
   - `pacotes/<nome>/CHANGELOG.md`: entrada nova com a versão e a data.

3. **Empacotar e assinar**
   - `ofs quarry publish` gera `<nome>-<versão>.tar.gz` a partir do `ofs.claim` e do `include`.
   - Assine com a chave de release (ver `docs/CHAVES.md`):
     `ssh-keygen -Y sign -f ~/.ssh/ofs-libs-release.pub -n ofs-quarry <nome>-<versão>.tar.gz`
     Gera `<nome>-<versão>.tar.gz.sig`.
   - Confira a assinatura local: `ssh-keygen -Y verify -f ~/.config/ofs/allowed_signers -I ofs-libs -n ofs-quarry -s <arquivo>.sig < <nome>-<versão>.tar.gz`.

4. **Release no GitHub**
   - Tag e título: `quarry-<nome>-<versão>`. Anexe o `.tar.gz` e o `.sig`.
   - Não reaproveite uma tag já publicada. Se o conteúdo mudou, use uma versão nova.

5. **Registro**
   - Acrescente a versão em `registry.json` com `sha256` e `size` do tarball publicado.
   - Atualize `channels` se a versão for a nova `latest`.
   - `python3 tools/valida_registro.py` passa.
   - `python3 tools/verifica_releases.py --pacote <nome>` passa (baixa o tarball e confere sha256, size e assinatura).

6. **Pull request**
   - A CI roda o validador do registro e a suíte. O job `releases` roda toda semana e também sob demanda (`workflow_dispatch`).

Se algum passo falhar depois da release estar publicada, não apague a versão antiga. Publique uma versão corrigida e avise no `CHANGELOG.md`.
