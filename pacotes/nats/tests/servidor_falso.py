import json, os, re, socketserver, sys, threading
trava, assinantes, vez = threading.RLock(), [], {}
ASSUNTO = re.compile(rb"[^\s]+")
def casa(filtro, assunto):
    f, a = filtro.split(b"."), assunto.split(b".")
    for i, x in enumerate(f):
        if x == b">": return len(a) > i
        if i >= len(a) or (x != b"*" and x != a[i]): return False
    return len(f) == len(a)
class C(socketserver.StreamRequestHandler):
    def manda(self, b):
        with trava: self.wfile.write(b)
    def entrega(self, assunto, resposta, corpo):
        with trava:
            alvos, grupos = [], {}
            for x in assinantes:
                if casa(x[1], assunto): (grupos.setdefault(x[2], []) if x[2] else alvos).append(x)
            for g, l in grupos.items(): vez[g] = vez.get(g, -1) + 1; alvos.append(l[vez[g] % len(l)])
            for con, _, _, sid in alvos: con.manda(b"MSG " + assunto + b" " + sid + b" " + (resposta + b" " if resposta else b"") + b"%d\r\n" % len(corpo) + corpo + b"\r\n")
    def handle(self):
        modo = self.server.modo
        self.manda(b"INFO " + json.dumps({"server_id": "x" * 9000, "max_payload": 200000, "headers": True, "tls_required": modo == "tls"}).encode() + b" \r\n")
        try: self.laco()
        except (ConnectionError, ValueError): pass
        finally:
            with trava: assinantes[:] = [x for x in assinantes if x[0] is not self]
    def laco(self):
        while (l := self.rfile.readline()):
            assert l.endswith(b"\r\n"), l
            p = l.split()
            if p[0] == b"CONNECT":
                o = json.loads(l[8:])
                if (o.get("user"), o.get("pass")) != ("ana", 'a"b\\') and o.get("auth_token") != "tk": return self.manda(b"-ERR 'Authorization Violation'\r\n")
            elif p[0] == b"PING": self.manda(b"PONG\r\n")
            elif p[0] == b"PONG": self.pongs = getattr(self, "pongs", 0) + 1
            elif p[0] == b"SUB":
                if p[1] == b"proibido": self.manda(b"-ERR 'Permissions Violation for Subscription to \"proibido\"'\r\n"); continue
                with trava: assinantes.append((self, p[1], p[2] if len(p) == 4 else b"", p[-1]))
            elif p[0] == b"UNSUB":
                with trava: assinantes[:] = [x for x in assinantes if not (x[0] is self and x[3] == p[1])]
            elif p[0] == b"PUB":
                b = self.rfile.read(int(p[-1])); assert self.rfile.read(2) == b"\r\n"
                if p[1] == b"derruba": return
                if p[1] == b"lixo": self.manda(b"MSG a 1 99999999999\r\n"); continue
                # um PING antes de cada entrega: o cliente tem de responder sozinho
                if p[1] == b"pongs": self.entrega(p[1], b"", b"%d" % getattr(self, "pongs", 0)); continue
                self.manda(b"PING\r\n")
                if p[1] == b"dobro": self.entrega(p[2], b"", b"%d" % (2 * int(b))); continue
                self.entrega(p[1], p[2] if len(p) == 4 else b"", b)
            else: return self.manda(b"-ERR 'Unknown Protocol Operation'\r\n")
class S(socketserver.ThreadingTCPServer): daemon_threads = True
def sobe(modo):
    s = S(("127.0.0.1", 0), C); s.modo = modo
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]
portas = f"{sobe('')} {sobe('tls')}"
with open(sys.argv[1] + ".tmp", "w") as f: f.write(portas)
os.replace(sys.argv[1] + ".tmp", sys.argv[1])
threading.Event().wait()
