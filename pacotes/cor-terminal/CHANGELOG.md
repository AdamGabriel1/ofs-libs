# Changelog — cor-terminal

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: sequências ANSI para negrito, sublinhado, cor de texto e de fundo (0 a 255) e reset.
- `cor_ativa(modo)` define o modo global; com modo desligado todas as funções devolvem texto puro.
- `cor_formata(texto, sequencias)` combina estilos em uma sequência só e fecha com reset.
- `cor_modo_ambiente()` lê `NO_COLOR` (sem decidir por TTY).
