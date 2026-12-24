import os, re, socket, sys
u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); u.bind(("127.0.0.1", 0))
with open(sys.argv[1] + ".tmp", "w") as f: f.write(str(u.getsockname()[1]))
os.replace(sys.argv[1] + ".tmp", sys.argv[1])
P = re.compile(rb'<(\d+)>1 \d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z (\S+) (\S+) - - (-|\[.*?[^\\]\]) (.*)', re.S)
while True:
    d, de = u.recvfrom(9000)
    m = P.fullmatch(d)
    # devolve o que entendeu, para o teste conferir
    u.sendto(b"|".join([m[1], m[3], m[4], m[5].decode("utf-8-sig").encode()]) if m else b"nao entendi", de)
