import os, socket, struct, sys, time
u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); u.bind(("127.0.0.1", 0))
with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(u.getsockname()[1]))
os.replace(sys.argv[1] + ".tmp", sys.argv[1])
def ts(t): t += 2208988800; return struct.pack(">II", int(t) & 0xffffffff, int(t % 1 * 2**32))
n = 0
while True:
    q, de = u.recvfrom(600)
    assert len(q) == 48 and q[0] == 0x23
    n += 1
    # 1: adiantado 1 hora; 2: atrasado; 3: em 2040; 4: recusa; 5: sem sincronia; 6: so resposta forjada; 7: curta
    d = {1: 3600, 2: -90.5, 3: 2208988800 - time.time()}.get(n, 0)
    a = time.time() + d
    r = bytes([0x24, 2]) + bytes(22) + q[40:48] + ts(a) + ts(a)
    if n == 1: u.sendto(r[:24] + b"forjada!" + r[32:], de)
    if n == 4: r = r[:1] + b"\0" + r[2:]
    if n == 5: r = b"\xe4" + r[1:]
    if n == 6: r = r[:24] + b"forjada!" + r[32:]
    if n == 7: r = r[:20]
    u.sendto(r, de)
