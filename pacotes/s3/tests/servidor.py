# S3 falso em 127.0.0.1, bucket "balde". Confere a assinatura V4 com uma implementacao propria e responde listagem em pedacos (chunked).
# Uso: python3 -I servidor.py  (imprime a porta livre)
import hashlib, hmac, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, quote, unquote, urlsplit
from xml.sax.saxutils import escape

SEGREDO, objetos = "segredo", {}


def mac(k, s):
    return hmac.new(k, s.encode(), hashlib.sha256).digest()


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def confere(self, corpo):
        campos = dict(p.strip().split("=", 1) for p in self.headers["Authorization"].split(" ", 1)[1].split(","))
        _, dia, regiao, serv, fim = campos["Credential"].split("/")
        nomes = campos["SignedHeaders"].split(";")
        u = urlsplit(self.path)
        # refaz a forma canonica a partir dos valores decodificados
        q = "&".join(sorted(f"{quote(k, safe='-_.~')}={quote(v[0], safe='-_.~')}" for k, v in parse_qs(u.query).items()))
        h = hashlib.sha256(corpo).hexdigest()
        can = "\n".join([self.command, quote(unquote(u.path), safe="/-_.~"), q, *(f"{n}:{self.headers[n]}" for n in nomes), "", ";".join(nomes), h])
        k = mac(mac(mac(mac(b"AWS4" + SEGREDO.encode(), dia), regiao), serv), fim)
        txt = "\n".join(["AWS4-HMAC-SHA256", self.headers["x-amz-date"], f"{dia}/{regiao}/{serv}/{fim}", hashlib.sha256(can.encode()).hexdigest()])
        return hmac.compare_digest(mac(k, txt).hex(), campos["Signature"]) and h == self.headers["x-amz-content-sha256"]

    def responde(self, st, corpo=b""):
        self.send_response(st)
        self.send_header("Transfer-Encoding", "chunked") if corpo else self.send_header("Content-Length", "0")
        self.end_headers()
        if corpo:
            self.wfile.write(b"%x\r\n%s\r\n0\r\n\r\n" % (len(corpo), corpo))

    def trata(self):
        corpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if not self.confere(corpo):
            return self.responde(403, b"<?xml version='1.0'?><Error><Code>SignatureDoesNotMatch</Code></Error>")
        u = urlsplit(self.path)
        nome = unquote(u.path)[len("/balde/"):]
        if self.command == "PUT":
            objetos[nome] = corpo
            return self.responde(200)
        if self.command == "DELETE":
            objetos.pop(nome, None)
            return self.responde(200)
        if nome:
            if nome not in objetos:
                return self.responde(404, b"<Error><Code>NoSuchKey</Code></Error>")
            return self.responde(200, objetos[nome])
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        achados = [n for n in sorted(objetos) if n.startswith(q.get("prefix", "")) and n > q.get("continuation-token", "")]
        pagina = achados[: int(q["max-keys"])]
        x = '<?xml version="1.0"?>\n<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/"><Name>balde</Name>'
        if len(achados) > len(pagina):
            x += f"<NextContinuationToken>{escape(pagina[-1])}</NextContinuationToken>"
        x += "".join(f"<Contents><Key>{escape(n)}</Key><ETag>&quot;x&quot;</ETag><Size>{len(objetos[n])}</Size></Contents>" for n in pagina)
        self.responde(200, (x + "</ListBucketResult>").encode())

    do_GET = do_PUT = do_DELETE = trata

    def log_message(self, *a):
        pass


srv = HTTPServer(("127.0.0.1", 0), H)
print(srv.server_port, flush=True)
srv.serve_forever()
