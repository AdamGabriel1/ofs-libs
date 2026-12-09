# Changelog — msgpack

## 0.1.0 — 2026-12-09 (beta)

- Primeira versão: escrita (`pack_nil`, `pack_bool`, `pack_int`, `pack_float`, `pack_str`, `pack_bin`, `pack_array`, `pack_map`) e leitura (`leitor`, `leia`, `restante`) de MessagePack.
- Leitura com erro explícito (`Item.ok == false`, `Leitor.erro`) para formato inválido, truncado, uint64 acima de 2^63-1 e str com byte 0x00.
- Não suportado: float32, extensões (ext/fixext) e timestamps.
