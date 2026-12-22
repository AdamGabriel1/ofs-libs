"""Servidor falso do protocolo 3.0 do PostgreSQL, para os testes. Uso: servidor_falso.py ARQUIVO_DA_PORTA

O usuario escolhe a forma de login; o texto do SQL escolhe a resposta. Confere cada mensagem do cliente com rigor.
"""
import base64
import hashlib
import hmac
import os
import socketserver
import struct
import sys
import time

SENHA = b"segredo"


def msg(tipo, corpo=b""):
    return tipo + struct.pack("!i", len(corpo) + 4) + corpo


def erro(codigo, texto):
    return msg(b"E", b"SERROR\0C" + codigo + b"\0M" + texto + b"\0\0")


def linhas(nomes, valores):
    r = msg(b"T", struct.pack("!h", len(nomes)) + b"".join(n + b"\0" + struct.pack("!ihihih", 0, 0, 25, -1, -1, 0) for n in nomes))
    for l in valores:
        r += msg(b"D", struct.pack("!h", len(l)) + b"".join(struct.pack("!i", -1) if v is None else struct.pack("!i", len(v)) + v for v in l))
    return r + msg(b"C", b"SELECT %d\0" % len(valores))


class Cliente(socketserver.StreamRequestHandler):
    def le(self, n):
        b = self.rfile.read(n)
        if len(b) != n:
            raise EOFError
        return b

    def recebe(self):
        t = self.le(1)
        return t, self.le(struct.unpack("!i", self.le(4))[0] - 4)

    def manda(self, b):
        self.wfile.write(b)

    def senha(self):
        t, c = self.recebe()
        assert t == b"p"
        return c

    def scram(self, usuario):
        self.manda(msg(b"R", struct.pack("!i", 10) + b"SCRAM-SHA-256-PLUS\0SCRAM-SHA-256\0\0"))
        c = self.senha()
        mec, resto = c.split(b"\0", 1)
        assert mec == b"SCRAM-SHA-256" and struct.unpack("!i", resto[:4])[0] == len(resto) - 4
        assert resto[4:].startswith(b"n,,")
        primeira = resto[7:]
        nonce = primeira.split(b"r=")[1] + base64.b64encode(os.urandom(9))
        # sal com byte 0 no meio
        sal, voltas = b"\x01\x00sal\x00" + os.urandom(10), 64
        desafio = b"r=" + nonce + b",s=" + base64.b64encode(sal) + b",i=%d" % voltas
        self.manda(msg(b"R", struct.pack("!i", 11) + desafio))
        final = self.senha()
        sem, prova = final.rsplit(b",p=", 1)
        assert sem == b"c=biws,r=" + nonce
        mac = lambda k, m: hmac.new(k, m, hashlib.sha256).digest()
        sp = hashlib.pbkdf2_hmac("sha256", SENHA, sal, voltas)
        ck, tudo = mac(sp, b"Client Key"), primeira + b"," + desafio + b"," + sem
        assina = mac(hashlib.sha256(ck).digest(), tudo)
        if base64.b64decode(prova) != bytes(a ^ b for a, b in zip(ck, assina)):
            self.manda(erro(b"28P01", b"senha errada"))
            return False
        v = mac(mac(sp, b"Server Key"), tudo)
        if usuario == b"mentiroso":
            v = bytes(32)
        if usuario != b"pula":
            self.manda(msg(b"R", struct.pack("!i", 12) + b"v=" + base64.b64encode(v)))
        return True

    def login(self):
        c = self.le(struct.unpack("!i", self.le(4))[0] - 4)
        assert struct.unpack("!i", c[:4])[0] == 196608 and c.endswith(b"\0\0")
        p = c[4:-2].split(b"\0")
        p = dict(zip(p[::2], p[1::2]))
        assert p[b"database"] == b"banco" and p[b"client_encoding"] == b"UTF8"
        u = p[b"user"]
        if u in (b"scram", b"mentiroso", b"pula"):
            if not self.scram(u):
                return False
        elif u == b"md5":
            sal = b"\x00\xff\x01\x80"
            self.manda(msg(b"R", struct.pack("!i", 5) + sal))
            h = hashlib.md5(hashlib.md5(SENHA + u).hexdigest().encode() + sal).hexdigest().encode()
            assert self.senha() == b"md5" + h + b"\0"
        elif u == b"claro":
            self.manda(msg(b"R", struct.pack("!i", 3)))
            assert self.senha() == SENHA + b"\0"
        elif u == b"gss":
            self.manda(msg(b"R", struct.pack("!i", 7)))
            return False
        self.manda(msg(b"R", struct.pack("!i", 0)) + msg(b"S", b"server_version\x0016.0\0") + msg(b"K", bytes(8)))
        return True

    def bind(self, c):
        assert c[:6] == b"\0\0\0\0" + c[4:6]
        n, i, v = struct.unpack("!H", c[4:6])[0], 6, []
        for _ in range(n):
            t = struct.unpack("!i", c[i:i + 4])[0]
            i += 4
            v.append(None if t < 0 else c[i:i + t])
            i += max(t, 0)
        assert c[i:] == b"\0\0"
        return v

    def roda(self, sql, v, estendida):
        """Devolve False se ja mandou tudo e o ReadyForQuery nao cabe."""
        if sql == b"ECO":
            r = linhas([b"c%d" % (i + 1) for i in range(len(v))], [v])
        elif sql == b"MUITAS":
            r = linhas([b"n"], [[b"%d" % i] for i in range(500)])
        elif sql == b"GRANDE":
            r = linhas([b"g"], [[b"x" * 200000]])
        elif sql == b"AVISO":
            r = msg(b"N", b"SNOTICE\0\0") + msg(b"S", b"TimeZone\0UTC\0") + msg(b"A", bytes(4) + b"c\0p\0") + linhas([b"n"], [[b"1"]])
        elif sql == b"INSERT":
            r = msg(b"n") + msg(b"C", b"INSERT 0 5\0")
        elif sql == b"":
            r = msg(b"n") + msg(b"I")
        elif sql == b"A;B":
            r = msg(b"C", b"INSERT 0 1\0") + msg(b"C", b"UPDATE 2\0")
        elif sql == b"BEGIN":
            self.tx, r = b"T", msg(b"C", b"BEGIN\0")
        elif sql in (b"COMMIT", b"ROLLBACK"):
            r = msg(b"C", (b"ROLLBACK" if self.tx == b"E" else sql) + b"\0")
            self.tx = b"I"
        elif sql == b"COPYIN":
            self.manda(msg(b"G", b"\0\0\0"))
            t, _ = self.recebe()
            while t == b"S":  # o servidor real ignora Sync durante o COPY
                t, _ = self.recebe()
            assert t == b"f"
            r = erro(b"57014", b"COPY cancelado")
        elif sql == b"COPYOUT":
            r = msg(b"H", b"\0\0\0") + msg(b"d", b"1\n") + msg(b"c") + msg(b"C", b"COPY 1\0")
        elif sql == b"CAI":
            raise EOFError
        elif sql == b"LIXO":
            r = b"D\0\0\0\0"
        elif sql == b"TORTA":
            r = linhas([b"a"], []) + msg(b"D", struct.pack("!hi", 1, 99) + b"x")
        elif sql == b"DORME":
            time.sleep(3)
            raise EOFError
        else:
            r = erro(b"42P01", b"tabela nao existe")
        if r.startswith(b"E") and self.tx == b"T":
            self.tx = b"E"
        self.manda(r)

    def handle(self):
        self.tx = b"I"
        try:
            if not self.login():
                return
            self.manda(msg(b"Z", self.tx))
            sql, v = b"", []
            while True:
                t, c = self.recebe()
                if t == b"X":
                    return
                if t == b"Q":
                    assert c.endswith(b"\0")
                    self.roda(c[:-1], [], False)
                    self.manda(msg(b"Z", self.tx))
                elif t == b"P":
                    assert c.startswith(b"\0") and c.endswith(b"\0\0\0")
                    sql = c[1:-3]
                    self.manda(msg(b"1"))
                elif t == b"B":
                    v = self.bind(c)
                    self.manda(msg(b"2"))
                elif t == b"D":
                    assert c == b"P\0"
                elif t == b"E":
                    assert c == bytes(5)
                    self.roda(sql, v, True)
                else:
                    assert t == b"S" and c == b""
                    self.manda(msg(b"Z", self.tx))
        except (EOFError, ConnectionError):
            pass


class Servidor(socketserver.ThreadingTCPServer):
    daemon_threads = True


with Servidor(("127.0.0.1", 0), Cliente) as s:
    with open(sys.argv[1] + ".tmp", "w") as f:
        f.write(str(s.server_address[1]))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
