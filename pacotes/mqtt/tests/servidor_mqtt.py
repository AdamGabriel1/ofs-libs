#!/usr/bin/env python3
# Broker MQTT 3.1.1 falso, so para os testes do mqtt_cliente (stdlib, sem dependencias).
# Uso: servidor_mqtt.py PORTA. Escuta em 127.0.0.1. Roteiro pelo conteudo:
#   CONNECT clientid "recusa"      -> CONNACK codigo 5
#   CONNECT clientid "sem_connack" -> PINGRESP no lugar do CONNACK
#   SUBSCRIBE "negada"             -> SUBACK 0x80
#   SUBSCRIBE "pre"                -> PUBLISH "pre" antes do SUBACK (vai para a fila do cliente)
#   SUBSCRIBE "grande"             -> PUBLISH com remaining length de 2000000 antes do SUBACK
#   SUBSCRIBE "lixo"               -> PUBLISH com remaining length invalido (5 bytes)
#   PUBLISH de qualquer topico     -> devolve o mesmo PUBLISH (eco, QoS 0)
#   PINGREQ                        -> PINGRESP
import socketserver
import sys


def le_exato(sock, n):
    dados = b""
    while len(dados) < n:
        parte = sock.recv(n - len(dados))
        if not parte:
            return None
        dados += parte
    return dados


def le_pacote(sock):
    cab = le_exato(sock, 1)
    if cab is None:
        return None, None
    mult, valor = 1, 0
    while True:
        b = le_exato(sock, 1)
        if b is None:
            return None, None
        valor += (b[0] & 127) * mult
        if not (b[0] & 128):
            break
        mult *= 128
    corpo = le_exato(sock, valor) if valor else b""
    return cab[0], corpo


def remaining(n):
    out = bytearray()
    while True:
        d = n % 128
        n //= 128
        if n:
            d |= 128
        out.append(d)
        if not n:
            break
    return bytes(out)


def publish(topico, payload):
    corpo = len(topico).to_bytes(2, "big") + topico + payload
    return bytes([0x30]) + remaining(len(corpo)) + corpo


class Handler(socketserver.BaseRequestHandler):
    def send(self, b):
        self.request.sendall(b)

    def handle(self):
        while True:
            tipo, corpo = le_pacote(self.request)
            if tipo is None:
                return
            if tipo == 0x10:  # CONNECT
                nome_len = int.from_bytes(corpo[0:2], "big")
                pos = 2 + nome_len + 1 + 1 + 2
                clid_len = int.from_bytes(corpo[pos:pos + 2], "big")
                clid = corpo[pos + 2:pos + 2 + clid_len]
                if clid == b"recusa":
                    self.send(bytes([0x20, 2, 0, 5]))
                elif clid == b"sem_connack":
                    self.send(bytes([0xD0, 0]))
                else:
                    self.send(bytes([0x20, 2, 0, 0]))
            elif tipo == 0x82:  # SUBSCRIBE
                pid = corpo[0:2]
                flen = int.from_bytes(corpo[2:4], "big")
                filtro = corpo[4:4 + flen]
                if filtro == b"pre":
                    self.send(publish(b"pre", b"p1"))
                elif filtro == b"grande":
                    self.send(bytes([0x30]) + remaining(2000000) + b"xx")
                    continue
                elif filtro == b"lixo":
                    self.send(bytes([0x30, 0x80, 0x80, 0x80, 0x80]))
                    continue
                codigo = 0x80 if filtro == b"negada" else 0
                self.send(bytes([0x90, 3]) + pid + bytes([codigo]))
            elif tipo & 0xF0 == 0x30:  # PUBLISH QoS 0 -> eco
                tlen = int.from_bytes(corpo[0:2], "big")
                topico = corpo[2:2 + tlen]
                self.send(publish(topico, corpo[2 + tlen:]))
            elif tipo == 0xC0:  # PINGREQ
                self.send(bytes([0xD0, 0]))
            elif tipo == 0xE0:  # DISCONNECT
                return


class Servidor(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    porta = int(sys.argv[1])
    with Servidor(("127.0.0.1", porta), Handler) as srv:
        srv.serve_forever()
