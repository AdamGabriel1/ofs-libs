# Servidor TLS de teste do https_cliente (so 127.0.0.1). Uso: python3 -I servidor_tls.py CERT CHAVE
# Imprime a porta livre na saida e responde "ola" a cada conexao TLS. Falhas de handshake sao ignoradas.
import socket
import ssl
import sys

ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(sys.argv[1], sys.argv[2])
srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.bind(("127.0.0.1", 0))
srv.listen(8)
print(srv.getsockname()[1], flush=True)
while True:
    raw, _ = srv.accept()
    raw.settimeout(5)
    try:
        with ctx.wrap_socket(raw, server_side=True) as s:
            s.recv(65536)
            s.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 3\r\nConnection: close\r\n\r\nola")
    except (OSError, ssl.SSLError):
        pass
    finally:
        raw.close()
