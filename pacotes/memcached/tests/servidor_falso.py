import os, socketserver, sys, time
D, M = {}, [0]
class C(socketserver.StreamRequestHandler):
    def handle(self):
        while True:
            l = self.rfile.readline()
            if not l: return
            assert l.endswith(b"\r\n"), l
            p = l.split()
            for k in [k for k, v in D.items() if v[1] and v[1] <= time.time()]: del D[k]
            if p[0] in (b"set", b"add", b"cas"):
                v = self.rfile.read(int(p[4])); assert self.rfile.read(2) == b"\r\n"
                e = int(p[3]); e = e and (e if e > 2592000 else time.time() + e)
                if p[1] == b"cheio": r = b"SERVER_ERROR object too large for cache"
                elif p[0] == b"add" and p[1] in D: r = b"NOT_STORED"
                elif p[0] == b"cas" and p[1] not in D: r = b"NOT_FOUND"
                elif p[0] == b"cas" and D[p[1]][2] != int(p[5]): r = b"EXISTS"
                else: M[0] += 1; D[p[1]] = (v, e, M[0]); r = b"STORED"
            elif p[0] == b"gets":
                if p[1] == b"mentira": r = b"VALUE outra 0 1 1\r\nx\r\nEND"
                elif p[1] == b"cai": self.wfile.write(b"VALUE cai 0 100 1\r\nabc"); return
                elif p[1] in D: v = D[p[1]]; r = b"VALUE %s 0 %d %d\r\n%s\r\nEND" % (p[1], len(v[0]), v[2], v[0])
                else: r = b"END"
            elif p[0] == b"delete": r = b"DELETED" if D.pop(p[1], None) else b"NOT_FOUND"
            elif p[0] in (b"incr", b"decr"):
                if p[1] not in D: r = b"NOT_FOUND"
                elif not D[p[1]][0].isdigit(): r = b"CLIENT_ERROR cannot increment or decrement non-numeric value"
                else: r = b"%d" % max(0, int(D[p[1]][0]) + int(p[2]) * (1 if p[0] == b"incr" else -1)); D[p[1]] = (r, 0, 0)
            else: r = b"ERROR"
            self.wfile.write(r + b"\r\n")
class S(socketserver.ThreadingTCPServer): daemon_threads = True
with S(("127.0.0.1", 0), C) as s:
    with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(s.server_address[1]))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
