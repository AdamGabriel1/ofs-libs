# Endpoint de token falso, com TLS, so em 127.0.0.1. Uso: python3 -I servidor.py CERT CHAVE
# Imprime a porta livre. Responde em pedacos (chunked), como os provedores reais, com o que recebeu.
import base64, json, ssl, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_POST(self):
        f = {k: v[0] for k, v in parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode()).items()}
        aut = self.headers.get("Authorization", "")
        quem = base64.b64decode(aut[6:]).decode() if aut.startswith("Basic ") else f"{f.get('client_id')}/{f.get('client_secret')}"
        st, r = 200, {"token_type": "Bearer", "expires_in": 3600, "scope": quem}
        if f.get("grant_type") == "refresh_token":
            r["access_token"] = "novo-" + f["refresh_token"]
        elif f.get("code") == "c&1" and f.get("redirect_uri") == "https://app.exemplo.com/volta?a=1":
            r.update(access_token="acesso-" + f["code_verifier"], refresh_token="r1", id_token="a.b.c")
        else:
            st, r = 400, {"error": "invalid_grant", "error_description": "codigo vencido"}
        b = json.dumps(r).encode()
        self.send_response(st)
        self.send_header("Transfer-Encoding", "chunked")
        self.end_headers()
        for p in (b[:7], b[7:]):
            self.wfile.write(b"%x\r\n%s\r\n" % (len(p), p))
        self.wfile.write(b"0\r\n\r\n")

    def log_message(self, *a):
        pass


class S(HTTPServer):
    def handle_error(self, *a):  # handshake recusado pelo cliente faz parte do teste
        pass


ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(sys.argv[1], sys.argv[2])
srv = S(("127.0.0.1", 0), H)
srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
print(srv.server_port, flush=True)
srv.serve_forever()
