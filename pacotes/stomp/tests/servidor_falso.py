import os, socketserver, sys
U = {b"\\r": b"\r", b"\\n": b"\n", b"\\c": b":", b"\\\\": b"\\"}
def des(s):
    r, i = b"", 0
    while i < len(s):
        if s[i:i+1] == b"\\": r += U[s[i:i+2]]; i += 2
        else: r += s[i:i+1]; i += 1
    return r
def esc(s): return s.replace(b"\\", b"\\\\").replace(b"\r", b"\\r").replace(b"\n", b"\\n").replace(b":", b"\\c")
class C(socketserver.StreamRequestHandler):
    def quadro(self):
        l = self.rfile.readline()
        if not l: return None, {}, b""
        cmd, h = l.rstrip(b"\n"), {}
        while (l := self.rfile.readline().rstrip(b"\n")):
            k, v = l.split(b":", 1)
            h.setdefault(*((k, v) if cmd == b"CONNECT" else (des(k), des(v))))
        if b"content-length" in h: b = self.rfile.read(int(h[b"content-length"])); assert self.rfile.read(1) == b"\0"
        else:
            b = b""
            while (x := self.rfile.read(1)) != b"\0": b += x
        return cmd, h, b
    def manda(self, cmd, h, b=b"", tam=True):
        if tam and b: h = {**h, b"content-length": b"%d" % len(b)}
        self.wfile.write(cmd + b"\n" + b"".join(esc(k) + b":" + esc(v) + b"\n" for k, v in h.items()) + b"\n" + b + b"\0\n")
    def handle(self):
        cmd, h, _ = self.quadro()
        if cmd is None: return
        assert cmd == b"CONNECT" and h[b"accept-version"] == b"1.2"
        if h[b"passcode"] != b"a:b\\": return self.manda(b"ERROR", {b"message": b"acesso negado"})
        self.wfile.write(b"CONNECTED\r\nversion:1.2\r\nserver:falso\r\n\r\n\0\r\n")
        filas, subs, n, pend = {}, {}, 0, {}
        while True:
            cmd, h, b = self.quadro()
            if cmd is None: return
            d = h.get(b"destination")
            if d == b"/queue/proibida": return self.manda(b"ERROR", {b"message": b"sem permissao"}, b"detalhe")
            if cmd == b"SEND": filas.setdefault(d, []).append((h, b))
            elif cmd == b"SUBSCRIBE": subs[d] = (h[b"id"], h[b"ack"])
            elif cmd == b"UNSUBSCRIBE": subs = {k: v for k, v in subs.items() if v[0] != h[b"id"]}
            elif cmd == b"NACK": filas.setdefault(pend[h[b"id"]][0], []).append(pend.pop(h[b"id"])[1])
            elif cmd == b"ACK": pend.pop(h[b"id"])
            # entrega antes do recibo, para testar a fila do cliente
            for d2, (sid, ack) in subs.items():
                while filas.get(d2):
                    m = filas[d2].pop(0); n += 1
                    e = {b"subscription": sid, b"message-id": b"m%d" % n, b"destination": d2, **{k: v for k, v in m[0].items() if k.startswith(b"x-")}}
                    if ack != b"auto": e[b"ack"] = b"k:%d" % n; pend[e[b"ack"]] = (d2, m)
                    self.manda(b"MESSAGE", e, m[1], tam=n % 2)
            self.manda(b"RECEIPT", {b"receipt-id": h[b"receipt"]})
            if cmd == b"DISCONNECT": return
class S(socketserver.ThreadingTCPServer): daemon_threads = True
with S(("127.0.0.1", 0), C) as s:
    with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(s.server_address[1]))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
