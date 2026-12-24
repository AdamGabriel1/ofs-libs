import os, re, socketserver, ssl, subprocess, sys, threading
cert = sys.argv[1] + ".pem"
subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", cert + ".key", "-out", cert, "-days", "2", "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"], check=True, stderr=subprocess.DEVNULL)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain(cert, cert + ".key")
M = {5: b"Subject: oi\r\n\r\ncorpo A9 OK\r\n)\r\n", 9: b"Subject: =?utf-8?q?ol=C3=A1?=\r\n\r\n" + "é grande\r\n".encode() * 9000}
F = {5: set(), 9: set()}
class C(socketserver.StreamRequestHandler):
    def handle(self):
        try: self.roda()
        except (ConnectionError, ssl.SSLError): pass
    def diz(self, s): self.wfile.write(s if isinstance(s, bytes) else s.encode())
    def roda(self):
        self.diz("* OK pronto\r\n")
        rw = False
        while True:
            l = self.rfile.readline()
            if not l: return
            l = l[:-2]; lits = []
            while (m := re.search(rb"\{(\d+)\}$", l)):
                if b"recusa" in l: break
                self.diz("+ manda\r\n"); lits.append(self.rfile.read(int(m[1]))); l = l[:m.start()] + b"%s" + self.rfile.readline()[:-2]
            tag, cmd = l.split(b" ", 1); fim = "OK feito"
            if cmd.startswith(b"LOGIN"):
                if (cmd, lits) not in [(rb'LOGIN "ana" "se\"n\\ha"', []), (b"LOGIN %s %s", [b"ana", "sénha".encode()])]: fim = "NO [AUTHENTICATIONFAILED] senha errada"
            elif cmd.startswith(b"LIST"):
                self.diz('* LIST (\\HasNoChildren) "/" INBOX\r\n* LIST (\\Sent) "/" "Itens enviados"\r\n* list () NIL "Exclu&AO0-dos \\"x\\" &- &2D3eAA-"\r\n* LIST () "\\\\" {5}\r\na"b\\c\r\n')
            elif cmd.startswith((b"SELECT", b"EXAMINE")):
                rw = cmd.startswith(b"SELECT")
                if b"nada" in cmd: fim = "NO nao existe"
                else: assert cmd.split(b" ", 1)[1] in (b'"INBOX"', b'"Exclu&AO0-dos"'), cmd; self.diz("* FLAGS (\\Seen)\r\n* 2 EXISTS\r\n* 0 RECENT\r\n")
            elif cmd == b"UID SEARCH UNSEEN": self.diz("* SEARCH" + "".join(" %d" % u for u in M if "\\Seen" not in F[u]) + "\r\n")
            elif cmd == b"UID SEARCH CHARSET UTF-8 SUBJECT %s": self.diz("* SEARCH 9\r\n" if lits == ["olá\"".encode()] else "* SEARCH\r\n")
            elif cmd.startswith(b"UID SEARCH"): fim = "BAD criterio"
            elif (m := re.fullmatch(rb"UID FETCH (\d+) \(UID BODY\.PEEK\[(HEADER)?\]\)", cmd)):
                u = int(m[1])
                self.diz("* 1 FETCH (FLAGS (\\Seen) UID 77)\r\n")
                if u == 7: self.diz('* 3 FETCH (UID 7 BODY[] "Subject: \\"curta\\"")\r\n')
                elif u in M: b = M[u].split(b"\r\n\r\n")[0] + b"\r\n\r\n" if m[2] else M[u]; self.diz(b"* 1 FETCH (UID %d BODY[%s] {%d}\r\n%s)\r\n" % (u, m[2] or b"", len(b), b))
                elif u == 66: self.diz("* 1 FETCH (UID 66 BODY[] {100}\r\nabc"); return
            elif (m := re.fullmatch(rb"UID STORE (\d+) ([+-])FLAGS\.SILENT \((\S+)\)", cmd)):
                if not rw: fim = "NO so leitura"
                elif m[2] == b"+": F[int(m[1])].add(m[3].decode())
                else: F[int(m[1])].discard(m[3].decode())
            elif cmd == b"LOGOUT": self.diz(b"* BYE\r\n" + tag + b" OK\r\n"); return
            else: fim = "BAD " + repr(cmd)
            self.diz(tag + b" " + fim.encode() + b"\r\n")
class S(socketserver.ThreadingTCPServer): daemon_threads = True
class T(S):
    def finish_request(self, req, end):
        try: super().finish_request(ctx.wrap_socket(req, server_side=True), end)
        except (ConnectionError, ssl.SSLError): pass
t = T(("127.0.0.1", 0), C); threading.Thread(target=t.serve_forever, daemon=True).start()
with S(("127.0.0.1", 0), C) as s:
    with open(sys.argv[1] + ".tmp", "w") as f: f.write("%d %d %s" % (s.server_address[1], t.server_address[1], cert))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
