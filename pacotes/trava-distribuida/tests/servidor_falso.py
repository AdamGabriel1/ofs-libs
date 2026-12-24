import os, socketserver, sys, time
D = {}
class C(socketserver.StreamRequestHandler):
    def handle(self):
        while True:
            l = self.rfile.readline()
            if not l: return
            a = []
            for _ in range(int(l[1:])):
                n = int(self.rfile.readline()[1:]); a.append(self.rfile.read(n).decode()); self.rfile.read(2)
            for k in [k for k, v in D.items() if v[1] <= time.time()]: del D[k]
            if a[0] == "SET":
                assert a[3:5] == ["NX", "PX"]
                if a[1] == "trava:erro": r = "-ERR cheio"
                elif a[1] in D: r = "$-1"
                else: D[a[1]] = (a[2], time.time() + int(a[5]) / 1000); r = "+OK"
            else:
                assert a[0] == "EVAL" and a[2] == "1" and a[1].startswith("if redis.call('get', KEYS[1]) == ARGV[1] then"), a
                meu = a[3] in D and D[a[3]][0] == a[4]
                if meu and "'del'" in a[1]: del D[a[3]]
                elif meu: D[a[3]] = (a[4], time.time() + int(a[5]) / 1000)
                r = ":%d" % meu
            self.wfile.write(r.encode() + b"\r\n")
class S(socketserver.ThreadingTCPServer): daemon_threads = True
with S(("127.0.0.1", 0), C) as s:
    with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(s.server_address[1]))
    os.replace(sys.argv[1] + ".tmp", sys.argv[1])
    s.serve_forever()
