"""Servidor falso de chat completions. Uso: servidor.py CERT CHAVE. Imprime a porta TLS e a porta sem TLS."""
import http.server, json, ssl, sys, threading
class C(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def responde(self, status, corpo, pedacos=False):
        b = corpo if isinstance(corpo, bytes) else json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(status); self.send_header("Content-Type", "application/json")
        if pedacos:
            self.send_header("Transfer-Encoding", "chunked"); self.end_headers()
            for i in range(0, len(b), 7): self.wfile.write(b"%x\r\n" % len(b[i:i+7]) + b[i:i+7] + b"\r\n")
            self.wfile.write(b"0\r\n\r\n")
        else: self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        self.close_connection = True
    def do_POST(self):
        o = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path != "/v1/chat/completions" or self.headers["Content-Type"] != "application/json": return self.responde(404, {"error": "rota"})
        if self.server.tls and self.headers["Authorization"] != "Bearer k1": return self.responde(401, {"error": {"message": "chave inválida", "type": "auth"}})
        if not self.server.tls and self.headers["Authorization"]: return self.responde(400, {"error": "nao esperava chave"})
        t = o["messages"][-1]["content"]
        if t == "503": return self.responde(503, b"<html>fora</html>")
        if t == "nulo": return self.responde(200, {"choices": [{"message": {"content": None}, "finish_reason": "tool_calls"}]})
        if t == "vazio": return self.responde(200, {"choices": []})
        if t == "json": t = 'Claro:\n```json\n{"idade": 30}\n```'
        elif t == "eco": t = json.dumps(o, ensure_ascii=False, sort_keys=True)
        self.responde(200, {"choices": [{"message": {"role": "assistant", "content": t}, "finish_reason": "length" if o.get("max_tokens") == 1 else "stop"}], "usage": {"prompt_tokens": 12, "completion_tokens": 3}}, pedacos=True)
class S(http.server.ThreadingHTTPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
a, b = S(("127.0.0.1", 0), C), S(("127.0.0.1", 0), C)
a.tls, b.tls = True, False
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain(sys.argv[1], sys.argv[2])
a.socket = ctx.wrap_socket(a.socket, server_side=True)
threading.Thread(target=b.serve_forever, daemon=True).start()
print(a.server_address[1], b.server_address[1], flush=True)
a.serve_forever()
