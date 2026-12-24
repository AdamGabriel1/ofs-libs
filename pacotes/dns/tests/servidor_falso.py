import os, socket, struct, sys, threading
def nome(s): return b"".join(bytes([len(x)]) + x.encode() for x in s.split(".")) + b"\0"
A = {
 ("um.teste", 1): [(1, bytes([10, 0, 0, 1])), (1, bytes([10, 0, 0, 2]))],
 ("www.teste", 1): [(5, nome("um.teste")), (1, bytes([10, 0, 0, 1]))],
 ("um.teste", 28): [(28, bytes.fromhex("20010db8000000000000000000000001")), (28, bytes(15) + b"\1"), (28, bytes.fromhex("20010db8000100000001000000010001")), (28, bytes(16)), (28, bytes.fromhex("20010db8000000000000000000000000"))],
 ("um.teste", 15): [(15, b"\0\x0a" + b"\4mail\xc0\x0c"), (15, b"\0\x14" + nome("b.x"))],
 ("um.teste", 16): [(16, b"\5v=abc\3 de"), (16, "\4é ".encode()[:1] + "é ".encode() + b"!")],
 ("_sip._tcp.teste", 33): [(33, struct.pack(">HHH", 1, 5, 5060) + nome("sip.teste"))],
 ("1.0.0.10.in-addr.arpa", 12): [(12, nome("um.teste"))],
 ("vazio.teste", 1): [],
 ("circulo.teste", 5): [(5, b"\xc0\x2b")],
 ("mal.teste", 1): [(1, b"\1\2\3")],
 ("grande.teste", 16): [(16, b"\xff" + b"x" * 255)] * 10,
}
def responde(q, tcp):
    i, ls = 12, []
    while q[i]: ls.append(q[i + 1:i + 1 + q[i]].decode()); i += q[i] + 1
    n, t = ".".join(ls).lower(), struct.unpack(">H", q[i + 1:i + 3])[0]
    perg = q[12:i + 5]
    if (n, t) not in A: return q[:2] + b"\x81\x83\0\1\0\0\0\0\0\0" + perg
    rs = A[n, t]
    if n == "grande.teste" and not tcp: return q[:2] + b"\x83\x80\0\1\0\0\0\0\0\0" + perg
    c = b"".join(b"\xc0\x0c" + struct.pack(">HHIH", tt, 1, 300, len(d)) + d for tt, d in rs)
    return q[:2] + b"\x81\x80\0\1" + struct.pack(">H", len(rs)) + b"\0\0\0\0" + perg + c
u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); u.bind(("127.0.0.1", 0))
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(("127.0.0.1", u.getsockname()[1])); s.listen()
def tcp():
    while True:
        c, _ = s.accept(); f = c.makefile("rb")
        r = responde(f.read(struct.unpack(">H", f.read(2))[0]), True)
        c.sendall(struct.pack(">H", len(r)) + r); f.close(); c.close()
threading.Thread(target=tcp, daemon=True).start()
with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(u.getsockname()[1]))
os.replace(sys.argv[1] + ".tmp", sys.argv[1])
while True:
    q, de = u.recvfrom(600)
    if b"\4mudo" in q: continue
    r = responde(q, False)
    # uma resposta forjada, com outro id, chega antes da verdadeira
    u.sendto(bytes([q[0] ^ 1]) + r[1:], de)
    u.sendto(r, de)
