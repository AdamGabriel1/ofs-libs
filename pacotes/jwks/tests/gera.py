"""Gera chaves e tokens com o openssl e grava os casos em DIR, para conferir o jwks contra outra implementacao."""
import base64, json, pathlib, re, subprocess, sys
d = pathlib.Path(sys.argv[1])
AGORA = 1_800_000_000
b = lambda x: base64.urlsafe_b64encode(x).decode().rstrip("=")
def ssl(*a, entra=None): return subprocess.run(["openssl", *a], input=entra, check=True, capture_output=True).stdout
def inteiros(der):
    # SEQUENCE com dois INTEGER curtos (assinatura ECDSA P-256)
    i, r = 2, []
    for _ in range(2):
        n = der[i + 1]; r.append(der[i + 2:i + 2 + n].lstrip(b"\0").rjust(32, b"\0")); i += 2 + n
    return b"".join(r)
def assina(chave, cab, corpo):
    e = b(json.dumps(cab).encode()) + "." + b(corpo if isinstance(corpo, bytes) else json.dumps(corpo, ensure_ascii=False).encode())
    s = ssl("dgst", "-sha256", "-sign", d / chave, entra=e.encode())
    return e + "." + b(inteiros(s) if cab["alg"] == "ES256" else s)
for nome, tam in (("rsa", 2048), ("rsa2", 3072), ("curta", 1024)):
    ssl("genpkey", "-algorithm", "RSA", "-pkeyopt", f"rsa_keygen_bits:{tam}", "-out", d / nome)
ssl("genpkey", "-algorithm", "EC", "-pkeyopt", "ec_paramgen_curve:P-256", "-out", d / "ec")
def jwk_rsa(nome, kid):
    m = ssl("rsa", "-in", d / nome, "-noout", "-modulus").decode().split("=")[1].strip()
    return {"kty": "RSA", "kid": kid, "use": "sig", "alg": "RS256", "n": b(bytes.fromhex(m)), "e": "AQAB"}
pub = ssl("pkey", "-in", d / "ec", "-pubout", "-outform", "DER")[-64:]
ec = {"kty": "EC", "kid": "e1", "crv": "P-256", "x": b(pub[:32]), "y": b(pub[32:])}
chaves = [jwk_rsa("rsa", "r1"), jwk_rsa("rsa2", "r2"), ec, {"kty": "OKP", "kid": "o", "crv": "Ed25519", "x": "AA"}, {**jwk_rsa("rsa", "cifra"), "use": "enc"}, jwk_rsa("curta", "c1")]
(d / "jwks").write_text(json.dumps({"keys": chaves}))
(d / "ruim").write_text(json.dumps({"keys": chaves[3:]}))
c = {"iss": "https://contas.exemplo", "aud": "meu-app", "sub": "42", "nome": "João", "exp": AGORA + 300, "nbf": AGORA - 5}
rs = lambda kid="r1", **k: {"alg": "RS256", "typ": "JWT", "kid": kid, **k}
sem = lambda k: {x: y for x, y in c.items() if x != k}
bom = assina("rsa", rs(), c)
casos = {
    "rs256": bom, "rsa3072": assina("rsa2", rs("r2"), c),
    "sem_kid": assina("rsa2", {"alg": "RS256"}, c),
    "aud_lista": assina("rsa", rs(), {**c, "aud": ["outro", "meu-app"]}),
    "na_folga": assina("rsa", rs(), {**c, "exp": AGORA - 30}),
    "x_kid": assina("rsa", rs("zz"), c), "x_kid_trocado": assina("rsa", rs("r2"), c), "x_uso": assina("rsa", rs("cifra"), c),
    "x_curta": assina("curta", rs("c1"), c),
    "x_vencido": assina("rsa", rs(), {**c, "exp": AGORA - 61}), "x_sem_exp": assina("rsa", rs(), sem("exp")),
    "x_exp_texto": assina("rsa", rs(), {**c, "exp": "9999999999"}), "x_futuro": assina("rsa", rs(), {**c, "nbf": AGORA + 61}),
    "x_iss": assina("rsa", rs(), {**c, "iss": "https://contas.exemplo.mal"}), "x_sem_iss": assina("rsa", rs(), sem("iss")),
    "x_aud": assina("rsa", rs(), {**c, "aud": "outro"}), "x_sem_aud": assina("rsa", rs(), sem("aud")), "x_aud_lista": assina("rsa", rs(), {**c, "aud": ["outro"]}),
    "x_crit": assina("rsa", rs(crit=["b64"]), c), "x_alg_none": b(b'{"alg":"none"}') + "." + bom.split(".")[1] + ".",
    "x_hs256": b(b'{"alg":"HS256","kid":"r1"}') + "." + ".".join(bom.split(".")[1:]),
    "x_alg_ec_na_rsa": b(b'{"alg":"ES256","kid":"r1"}') + "." + ".".join(bom.split(".")[1:]),
    "x_corpo": bom.split(".")[0] + "." + b(json.dumps({**c, "sub": "1"}).encode()) + "." + bom.split(".")[2],
    "x_partes": bom + ".x", "x_duas": bom.rsplit(".", 1)[0], "x_vazio": "", "x_b64": bom[:-3] + "*" + bom[-2:],
    "x_nao_json": assina("rsa", rs(), b"oi"), "x_nul": assina("rsa", rs(), json.dumps(c).encode() + b"\0"),
}
# varias assinaturas ES256: r ou s com zero a esquerda ou bit alto mudam o DER
for i in range(24): casos[f"es256_{i}"] = assina("ec", {"alg": "ES256", "kid": "e1"}, {**c, "n": i})
es = casos["es256_0"]; casos["x_es256_adulterado"] = es[:-6] + ("A" if es[-6] != "A" else "B") + es[-5:]
(d / "casos").write_text("".join(f"{k} {v}\n" for k, v in casos.items()))
