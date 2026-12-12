# Chaves de assinatura do Quarry

As releases são assinadas com `ssh-keygen -Y sign -n ofs-quarry`. Quem tem a chave privada consegue publicar um pacote que o Quarry aceita. Por isso ela fica fora do repositório e fora da CI.

## Chave atual

- Tipo: ed25519, principal `ofs-libs`.
- Fingerprint (SHA256): `SHA256:8f20dKQL8askV+lvdIFpI5/jcs2ZpxLQK20BVGL1kSg`
- Chave pública: `keys/allowed_signers` (no repositório). É a única raiz de confiança usada por `tools/publica.sh` e pelos verificadores. A cópia `~/.config/ofs/allowed_signers` da máquina de quem consome o Quarry serve só ao consumidor (`OFS_QUARRY_ALLOWED_SIGNERS` aponta outro caminho, se preciso); não a use como referência ao publicar.
- Chave privada: `~/.ssh/ofs-libs-release`, com senha. Fica somente na máquina do mantenedor.

## Quem pode assinar

Somente quem tem a chave privada. Hoje é um único mantenedor. Não há assinatura na CI: o job `releases` só confere assinaturas, nunca assina.

## Como usar a chave com segurança

- Carregue a chave no agente só pelo tempo de uma publicação, com confirmação por uso: `ssh-add -c ~/.ssh/ofs-libs-release` e depois `ssh-add -d ~/.ssh/ofs-libs-release` ao terminar. É o mesmo comando que `tools/publica.sh` sugere.
- Não cole a chave privada em chat, issue, PR ou log. Se ela apareceu em algum lugar, trate como vazada (ver abaixo).

## Rotação (rotina)

1. Gere o par novo: `ssh-keygen -t ed25519 -C "ofs-libs release" -f ~/.ssh/ofs-libs-release-nova`.
2. Troque a linha de `keys/allowed_signers` e de `~/.config/ofs/allowed_signers` pela chave pública nova.
3. Assine as releases futuras com a chave nova. As releases antigas continuam verificáveis pela chave antiga: mantenha-a no histórico do `allowed_signers` com outra identidade (`ofs-libs-antiga`) até que todas tenham sido reassinadas, se for preciso.
4. Atualize o fingerprint nesta página.
5. Apague a chave privada antiga depois de confirmar que nenhuma publicação depende dela.

## Se a chave vazar

1. Pare de publicar.
2. Gere um par novo e troque `allowed_signers` (passos acima).
3. Retire a chave vazada de `allowed_signers`. Releases assinadas por ela passam a ser inválidas: avise os usuários no README e no `CHANGELOG.md`.
4. Reassine os pacotes afetados com a chave nova, publique versões novas e atualize `registry.json`.
5. Confira cada release com `python3 tools/verifica_releases.py`.
