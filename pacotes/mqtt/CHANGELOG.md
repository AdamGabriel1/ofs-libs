# Changelog

## 0.1.1 — 2026-12-25

- Passa a usar `ofsweb` 1.0.

## 0.1.0

- Primeira versão: codec MQTT 3.1.1 (`lib/mqtt_pacote.ofs`: CONNECT, CONNACK, PUBLISH
  QoS 0, SUBSCRIBE, SUBACK, PINGREQ, PINGRESP, DISCONNECT, remaining length) e cliente
  sobre TCP (`lib/mqtt_cliente.ofs`: `mqtt_conectar`, `mqtt_publicar`, `mqtt_assinar`,
  `mqtt_proxima`, `mqtt_ping`, `mqtt_desconectar`).
- Entradas da rede validadas com erro explícito: remaining length acima de 4 bytes ou
  de 268435455, pacote recebido acima de 1 MiB, strings acima de 65535 bytes, NUL em
  tópico, packet id fora de 1..65535, filtros com curinga mal posicionado.
- Fora desta versão: QoS 1 e 2, TLS, sessão persistente (clean session é sempre 1).
- Testes em `tests/` (vetores da spec 3.1.1 e cliente contra broker falso em Python).
