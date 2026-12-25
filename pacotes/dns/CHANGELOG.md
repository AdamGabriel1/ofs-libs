# Changelog

## 0.1.3 — 2026-12-25

- Passa a usar `codificacao` 1.0.

## 0.1.2 — 2026-12-25

- O prazo (`net.timeout_s`) vale também no UDP; antes era fixo em 5 s por tentativa.

## 0.1.1 (2026-12-24)

- Troca `net.udp_*` por socket direto (libc), para funcionar no OFS 3.0.11.

## 0.1.0

- Primeira versão. Consultas DNS: A, AAAA, CNAME, MX, TXT, NS, PTR e SRV.
