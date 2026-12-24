# Processo de release de um pacote

Use esta lista ao publicar um pacote novo ou uma nova versão. Cada passo diz o que conferir antes de seguir.

A partir daqui, `tools/publica.sh <pacote>` faz os passos 3 a 5 (empacotar, assinar, conferir a assinatura, criar a release, atualizar `registry.json` e assiná-lo). Use-o em vez de montar os comandos à mão. Ele não faz commit, não roda `gera_status.py` e não cria release para nova versão de pacote já registrado (ver passo 5).

1. **Código e testes**
   - Alterações em `pacotes/<nome>/`. Nenhum arquivo copiado de terceiros sem entrada no `NOTICE`.
   - `bash pacotes/<nome>/tests/run.sh` passa. Para o ofsweb, rode `bash pacotes/ofsweb/tests/run.sh` com `OFS` apontando para o binário do upstream.
   - `bash tests/run_all.sh` passa (o mesmo que a CI roda no job `suites`).

2. **Versão e metadados**
   - `pacotes/<nome>/ofs.claim`: `version`, `main`, `license` e `[deps]` atualizados.
   - `pacotes/<nome>/CHANGELOG.md`: entrada nova com a versão e a data.
   - Faça commit e push do pacote. `tools/publica.sh --confirmar` recusa a publicação se o commit não estiver no remoto.

3. **Empacotar, assinar e conferir (automático)**
   - Rode `OFS_SOURCE=<repo do ofs> tools/publica.sh <nome>`. Sem `--confirmar` ele roda testes, validador e empacotamento (`ofs quarry publish`), assina e confere a assinatura, e não envia nada.
   - Pré-requisitos: `OFS_SOURCE` apontando para o repositório do OFS, e a chave de release carregada no ssh-agent (`SSH_AUTH_SOCK`). Ver `docs/CHAVES.md`.
   - A assinatura é conferida contra `keys/allowed_signers` deste repositório. Essa é a raiz de confiança: o que está versionado aqui, revisado por PR. Não use cópias locais como referência.
   - Referência do comando manual, se precisar: `ssh-keygen -Y sign -f ~/.ssh/ofs-libs-release.pub -n ofs-quarry <arquivo>.tar.gz` e `ssh-keygen -Y verify -f keys/allowed_signers -I ofs-libs -n ofs-quarry -s <arquivo>.tar.gz.sig < <arquivo>.tar.gz`.

4. **Release no GitHub (automático)**
   - `tools/publica.sh <nome> --confirmar` cria a release `quarry-<nome>-<versão>` com o `.tar.gz` e o `.sig` anexados, no commit atual.
   - Não reaproveite uma tag já publicada. Se o conteúdo mudou, use uma versão nova.

5. **Registro (automático, com conferência)**
   - O mesmo `--confirmar` acrescenta a versão em `registry.json` com `sha256` e `size` do tarball, e tira o pacote de `catalogo/nao-registrados.json` se estiver lá.
   - Depois, rode `python3 tools/valida_registro.py` e `python3 tools/verifica_releases.py --pacote <nome>` (baixa o tarball e confere sha256, size e assinatura). O script já roda os dois.
   - `tools/publica.sh` só serve para pacote novo: no início ele recusa pacote já presente em `registry.json` (`já está no registro`), antes de empacotar ou criar release. Para nova versão de pacote já registrado, crie a release à mão (passo 4), acrescente a versão e os `channels` em `registry.json`, gere a assinatura do registro e confira com os dois validadores.
   - Assinatura do registro (namespace `ofs-quarry-registro`), feita por `publica.sh` e, na mão, com `ssh-keygen -Y sign -f ~/.ssh/ofs-libs-release.pub -n ofs-quarry-registro registry.json` (gera `registry.json.sig`). Confira com `python3 tools/verifica_registro_assinado.py`.
   - Regenere `catalogo/status.json` com `python3 tools/gera_status.py` (manual: o script não roda esse passo). Depois faça commit de `registry.json`, `registry.json.sig`, `catalogo/nao-registrados.json` e `catalogo/status.json`. A CI roda `gera_status.py --checar`, então o `status.json` precisa estar em dia.

6. **Pull request**
   - A CI roda o validador do registro e a suíte. O job `releases` roda toda semana e também sob demanda (`workflow_dispatch`).
   - Exigir a revisão do mantenedor (CODEOWNERS para `keys/`, `registry.json`, `registry.json.sig` e `tools/publica.sh`) depende de habilitar a proteção de branch no GitHub ("Require review from Code Owners"); essa configuração não foi feita aqui e precisa ser ativada pelo dono do repositório.

Enquanto a versão nova não é publicada, declare-a em `catalogo/versoes-pendentes.json` (`name`, `versao`, `motivo`), para o validador aceitar o `ofs.claim` à frente do registro. Ao publicar, remova a entrada.

Se algum passo falhar depois da release estar publicada, não apague a versão antiga. Publique uma versão corrigida e avise no `CHANGELOG.md`.
