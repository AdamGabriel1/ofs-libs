# Changelog — oes-odl

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: `oes_odl.compila(entrada, saida)` escolhe a ferramenta pela extensão (`.oes` → `oesc`, `.odl` → `odlc`).
- Erros explícitos para arquivo inexistente, extensão não suportada, ferramenta ausente e falha de compilação (saída não gerada).
- Ferramentas lidas de `OES_ODL_FERRAMENTAS` (padrão `/usr/share/ofs/tools`).
