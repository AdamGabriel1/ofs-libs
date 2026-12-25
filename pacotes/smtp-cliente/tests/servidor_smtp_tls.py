#!/usr/bin/env python3
# servidor SMTP de teste com STARTTLS e AUTH (LOGIN/PLAIN). Roda em 127.0.0.1
# numa porta livre e imprime a porta na primeira linha do stdout.
# Uso: servidor_smtp_tls.py CERT.pem CHAVE.pem
# Credenciais validas: usuario@teste / senha123.
import socket
import ssl
import sys
import threading
import time

cert, key = sys.argv[1], sys.argv[2]
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(cert, key)

DADOS = {}
lock = threading.Lock()

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("127.0.0.1", 0))
srv.listen(16)
print(srv.getsockname()[1], flush=True)


def linha(sk):
    buf = b""
    while not buf.endswith(b"\r\n"):
        b = sk.recv(1)
        if not b:
            return None
        buf += b
        if len(buf) > 65536:
            return None
    return buf[:-2].decode("utf-8", "replace")


def resp(sk, codigo, texto):
    sk.sendall(f"{codigo} {texto}\r\n".encode())


def le_dados(sk):
    """Le o conteudo do DATA ate \r\n.\r\n; devolve (cru, n_bytes)."""
    buf = b""
    while not buf.endswith(b"\r\n.\r\n"):
        b = sk.recv(1)
        if not b:
            return buf, len(buf)
        buf += b
        if len(buf) > 2097152:
            return buf, len(buf)
    return buf, len(buf)


def ehlo(sk, tls_feito):
    # linhas de capacidade vem "250-..." (hifen = continua) e a ultima "250 OK" (espaco)
    caps = "250-teste\r\n250-SIZE 1048576\r\n"
    if tls_feito:
        caps += "250-AUTH LOGIN PLAIN\r\n"
    else:
        caps += "250-STARTTLS\r\n250-AUTH LOGIN PLAIN\r\n"
    sk.sendall(caps.encode())
    resp(sk, 250, "OK")


def autentica_login(sk):
    resp(sk, 334, "VXNlcm5hbWU6")
    u = linha(sk)
    if u is None:
        return False
    resp(sk, 334, "UGFzc3dvcmQ6")
    p = linha(sk)
    if p is None:
        return False
    import base64
    try:
        usuario = base64.b64decode(u).decode()
        senha = base64.b64decode(p).decode()
    except Exception:
        resp(sk, 501, "decodificacao")
        return False
    if usuario == "usuario@teste" and senha == "senha123":
        resp(sk, 235, "autenticado")
        return True
    resp(sk, 535, "credenciais recusadas")
    return False


def autentica_plain(sk, arg):
    import base64
    try:
        bruto = base64.b64decode(arg)
        partes = bruto.split(b"\x00")
        usuario = partes[1].decode()
        senha = partes[2].decode()
    except Exception:
        resp(sk, 501, "decodificacao")
        return
    if usuario == "usuario@teste" and senha == "senha123":
        resp(sk, 235, "autenticado")
    else:
        resp(sk, 535, "credenciais recusadas")


def trata(conn, addr):
    conn.settimeout(10)
    tls_feito = False
    try:
        resp(conn, 220, "teste ESMTP pronto")
        while True:
            l = linha(conn)
            if l is None:
                break
            mai = l.upper()
            if mai.startswith("EHLO"):
                ehlo(conn, tls_feito)
            elif mai.startswith("HELO"):
                resp(conn, 250, "teste")
            elif mai.startswith("STARTTLS"):
                if tls_feito:
                    resp(conn, 503, "TLS ja negociado")
                    continue
                resp(conn, 220, "pronto para TLS")
                conn = ctx.wrap_socket(conn, server_side=True)
                conn.settimeout(10)
                tls_feito = True
            elif mai.startswith("AUTH LOGIN"):
                autentica_login(conn)
            elif mai.startswith("AUTH PLAIN"):
                autentica_plain(conn, l.split(" ", 2)[2] if l.count(" ") >= 2 else "")
            elif mai.startswith("AUTH"):
                resp(conn, 504, "mecanismo desconhecido")
            elif mai.startswith("MAIL FROM:"):
                de = l.split(":", 1)[1].strip()
                if de.lower().startswith("<ruim@"):
                    resp(conn, 550, "remetente recusado")
                else:
                    resp(conn, 250, "ok")
            elif mai.startswith("RCPT TO:"):
                para = l.split(":", 1)[1].strip()
                if para.lower().startswith("<naoexiste@"):
                    resp(conn, 550, "destinatario recusado")
                else:
                    resp(conn, 250, "ok")
            elif mai.startswith("DATA"):
                resp(conn, 354, "mande o corpo")
                cru, n = le_dados(conn)
                if b"LENTO" in cru:
                    time.sleep(2)  # servidor real demora para aceitar a mensagem
                resp(conn, 250, f"recebido {n} bytes")
            elif mai.startswith("RSET"):
                resp(conn, 250, "ok")
            elif mai.startswith("QUIT"):
                resp(conn, 221, "tchau")
                break
            else:
                resp(conn, 500, "comando desconhecido")
    except (socket.timeout, OSError):
        pass
    finally:
        try:
            conn.close()
        except OSError:
            pass


while True:
    try:
        conn, addr = srv.accept()
    except OSError:
        break
    threading.Thread(target=trata, args=(conn, addr), daemon=True).start()
