# Quarry (cópia)

Cópia de `ofs/tools/quarry.ofs` e `ofs/tools/quarry_json.ofs` do projeto
[Obsidian-Fault-Script](https://github.com/Samwns/Obsidian-Fault-Script) no commit `3bf46f0`.
Licença Apache 2.0 (`LICENSE` desta pasta é a do projeto de origem).

O `ofs quarry` (wrapper do `ofs`) compila a ferramenta a partir de `OFS_SOURCE/tools/quarry.ofs`,
então ele precisa de uma árvore do OFS com `ofs/tools/`. Esta cópia serve para leitura, auditoria e
para ficar fixada no mesmo commit do registro deste repositório.

Uso com o registro deste repositório:

```bash
OFS_SOURCE=/caminho/Obsidian-Fault-Script/ofs \
OFS_QUARRY_REGISTRY=/caminho/ofs-libs/registry.json \
OFS_QUARRY_ALLOWED_SIGNERS=/caminho/ofs-libs/keys/allowed_signers \
ofs quarry add regex
```

Verificado em 2026-12-07: `ofs quarry add regex` baixou o pacote, conferiu a assinatura
(`assinatura conferida: regex@0.1.0 (ofs-libs)`) e instalou em `OFS_LIB_HOME`.
