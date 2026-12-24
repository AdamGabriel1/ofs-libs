import hashlib, os, socketserver, ssl, struct, subprocess, sys
cert = sys.argv[1] + ".pem"
subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", cert + ".key", "-out", cert, "-days", "2", "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"], check=True, stderr=subprocess.DEVNULL)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain(cert, cert + ".key")
SENHA = "sénha".encode()
s1 = lambda b: hashlib.sha1(b).digest()
s2 = lambda b: hashlib.sha256(b).digest()
xor = lambda a, b: bytes(x ^ y for x, y in zip(a, b))
def prova(m, sal): return xor(s1(SENHA), s1(sal + s1(s1(SENHA)))) if m == "n" else xor(s2(SENHA), s2(s2(s2(SENHA)) + sal))
NOME = {"n": b"mysql_native_password", "s": b"caching_sha2_password"}
def var(n): return bytes([n]) if n < 251 else b"\xfc" + struct.pack("<H", n) if n < 65536 else b"\xfd" + struct.pack("<I", n)[:3] if n < 1 << 24 else b"\xfe" + struct.pack("<Q", n)
def vs(b): return var(len(b)) + b
def eof(st=2): return b"\xfe\0\0" + struct.pack("<H", st)
def ok(af=0, i=0, st=2): return b"\0" + var(af) + var(i) + struct.pack("<HH", st, 0)
def err(n, m): return b"\xff" + struct.pack("<H", n) + b"#HY000" + m.encode()
def col(n, t, fl=0): return vs(b"def") + vs(b"b") + vs(b"t") + vs(b"t") + vs(n.encode()) + vs(b"") + b"\x0c" + struct.pack("<HIBHBH", 45, 99, t, fl, 0, 0)
TODOS = [("ti", 1, 0, struct.pack("<b", -5)), ("tu", 1, 32, b"\xfb"), ("si", 2, 0, struct.pack("<h", -300)), ("ano", 13, 32, struct.pack("<H", 2024)),
 ("i", 3, 0, struct.pack("<i", -70000)), ("m", 9, 0, struct.pack("<i", 8388607)), ("bi", 8, 0, struct.pack("<q", -2**63)), ("bu", 8, 32, struct.pack("<Q", 2**64 - 1)),
 ("f", 4, 0, struct.pack("<f", 1.5)), ("d", 5, 0, struct.pack("<d", -0.1)), ("nulo", 3, 0, None), ("dec", 246, 0, vs(b"12.50")),
 ("da", 10, 0, b"\4" + struct.pack("<HBB", 2024, 3, 5)), ("dt", 12, 0, b"\7" + struct.pack("<HBBBBB", 2024, 3, 5, 10, 0, 9)), ("ts", 7, 0, b"\x0b" + struct.pack("<HBBBBBI", 2024, 3, 5, 10, 0, 9, 1200)),
 ("d0", 12, 0, b"\0"), ("h", 11, 0, b"\x08" + struct.pack("<BIBBB", 1, 2, 3, 4, 5)), ("h0", 11, 0, b"\0"), ("tx", 253, 0, vs("é'".encode()))]
class C(socketserver.BaseRequestHandler):
    def le(self, n):
        b = b""
        while len(b) < n:
            x = self.request.recv(n - len(b))
            if not x: raise EOFError
            b += x
        return b
    def pac(self):
        h = self.le(4); assert h[3] == self.seq & 255, (h, self.seq); self.seq += 1
        return self.le(int.from_bytes(h[:3], "little"))
    def manda(self, *ps):
        for p in ps:
            while True:
                q, p = p[:0xffffff], p[0xffffff:]
                self.request.sendall(len(q).to_bytes(3, "little") + bytes([self.seq & 255]) + q); self.seq += 1
                if len(q) < 0xffffff: break
    def handle(self):
        try: self.roda()
        except (EOFError, ConnectionError, ssl.SSLError): pass
    def entra(self):
        self.seq = 0; sal = bytes(range(33, 53)); caps = 0xffffffff
        self.manda(b"\x0a8.0.99-falso\0" + struct.pack("<I", 7) + sal[:8] + b"\0" + struct.pack("<HBHHB", caps & 0xffff, 45, 2, caps >> 16, 21) + bytes(10) + sal[8:] + b"\0" + NOME["s"] + b"\0")
        p = self.pac(); tls = False
        if len(p) == 32:
            assert struct.unpack("<I", p[:4])[0] & 2048
            self.request = ctx.wrap_socket(self.request, server_side=True); tls = True; p = self.pac()
        cap = struct.unpack("<I", p[:4])[0]; assert cap & 128 == 0 and p[8] == 45 and p[9:32] == bytes(23)
        u, r = p[32:].split(b"\0", 1); a, r = r[1:1 + r[0]], r[1 + r[0]:]
        bd, r = r.split(b"\0", 1) if cap & 8 else (b"", r); assert r == NOME["s"] + b"\0"
        u = u.decode()
        if u == "vazio": return a == b"" or err(1045, "x")
        if u == "nativo":
            sal = bytes(range(60, 80)); self.manda(b"\xfe" + NOME["n"] + b"\0" + sal + b"\0"); a = self.pac()
            return a == prova("n", sal) or err(1045, "Access denied")
        if u == "claro": self.manda(b"\xfemysql_clear_password\0"); self.pac(); os._exit(1)
        if a != prova("s", sal): return err(1045, "Access denied")
        if u == "frio":
            self.manda(b"\1\4")
            if not tls: assert not self.request.recv(1); raise EOFError
            return self.pac() == SENHA + b"\0" or err(1045, "x")
        self.manda(b"\1\3"); return bd in (b"", b"loja") or err(1049, "Unknown database")
    def linhas(self, cols, ls, st=2):
        self.manda(var(len(cols)), *cols, eof(), *ls, eof(st))
    def roda(self):
        r = self.entra(); self.manda(ok() if r is True else r)
        if r is not True: return
        st = {}; n = 0; log = []; abertos = 0
        while True:
            self.seq = 0; p = self.pac(); q = p[1:].decode("utf-8", "replace")
            if p[0] == 1: return
            if p[0] == 3:
                log.append(q)
                if q == "SELECT texto": self.linhas([col("a", 253), col("b", 3)], [vs("olá".encode()) + b"\xfb", vs(b"") + vs(b"7")])
                elif q == "SELECT 1 WHERE 0": self.linhas([col("1", 3)], [])
                elif q == "GRANDE": self.linhas([col("g", 252)], [vs(b"x" * 17000000)])
                elif q == "CALL p": self.linhas([col("a", 3)], [vs(b"1")], 10); self.linhas([col("b", 3)], [vs(b"2")], 10); self.manda(ok(5))
                elif q == "CALL ruim": self.linhas([col("a", 3)], [vs(b"1")], 10); self.manda(err(1690, "fora da faixa"))
                elif q == "MEIO": self.manda(var(1), col("a", 3), eof(), vs(b"1"), err(1317, "interrompida"))
                elif q == "ARQUIVO": self.manda(b"\xfb/etc/passwd")
                elif q == "MAL": self.manda(var(1), b"\xfa\xfa")
                elif q == "LOG": self.linhas([col("l", 253)], [vs(";".join(log[-4:-1]).encode())])
                elif q == "ABERTOS": self.linhas([col("n", 3)], [vs(b"%d" % abertos)])
                elif q.startswith("ERRO"): self.manda(err(1064, "sintaxe"))
                else: self.manda(ok(3, 1 << 33))
            elif p[0] == 22:
                if "tabela_ruim" in q: self.manda(err(1146, "tabela nao existe")); continue
                n += 1; k = q.count("?"); st[n] = (q, k); abertos += 1; todos = "todos" in q; eco = "eco" in q
                nc = len(TODOS) if todos else k if eco else 0
                self.manda(b"\0" + struct.pack("<IHHBH", n, nc, k, 0, 0))
                for z in (k, nc):
                    if z: self.manda(*[col("?", 253)] * z, eof())
            elif p[0] == 25: st.pop(struct.unpack("<I", p[1:])[0]); abertos -= 1
            else:
                assert p[0] == 23 and p[5:10] == b"\0\1\0\0\0"
                q, k = st[struct.unpack("<I", p[1:5])[0]]; m = (k + 7) // 8; nul, r = p[10:10 + m], p[10 + m:]
                assert r[0] == 1 and r[1:1 + 2 * k] == b"\xfd\0" * k; r = r[1 + 2 * k:]; vals = []
                for i in range(k):
                    if nul[i // 8] >> i % 8 & 1: vals.append(None); continue
                    t = {252: 2, 253: 3, 254: 8}.get(r[0], 0); z = int.from_bytes(r[1:1 + t], "little") if t else r[0]
                    vals.append(r[1 + t:1 + t + z]); r = r[1 + t + z:]
                assert r == b""
                def bina(cs):
                    b = bytearray((len(cs) + 9) // 8)
                    for i, x in enumerate(cs):
                        if x is None: b[(i + 2) // 8] |= 1 << (i + 2) % 8
                    return b"\0" + bytes(b) + b"".join(x for x in cs if x is not None)
                if "todos" in q: self.linhas([col(a, t, f) for a, t, f, _ in TODOS], [bina([x[3] for x in TODOS])])
                elif "eco" in q: self.linhas([col("c%d" % i, 253) for i in range(k)], [bina([None if v is None else vs(v) for v in vals])])
                elif "repete" in q: self.manda(err(1062, "Duplicate entry"))
                else: self.manda(ok(1, 42))
class S(socketserver.ThreadingTCPServer): daemon_threads = True
with S(("127.0.0.1", 0), C) as s:
    with open(sys.argv[1] + ".tmp", "w") as f: f.write("%d %s" % (s.server_address[1], cert))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
