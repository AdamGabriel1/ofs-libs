"""Conversa com exemplos/uso.ofs por entrada e saida padrao, como um cliente MCP."""
import json, os, subprocess, sys
p = subprocess.Popen(["ofs", "run", sys.argv[1]], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8", env={**os.environ, "OFS_PROGRESS": "plain"})
def pede(i, metodo, **params):
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": metodo, "params": params}) + "\n"); p.stdin.flush()
    r = json.loads(p.stdout.readline())
    assert r["id"] == i, r
    return r["result"]
assert pede(1, "initialize", protocolVersion="2025-11-25", capabilities={}, clientInfo={"name": "t", "version": "1"})["serverInfo"]["name"] == "calculadora"
p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
assert [f["name"] for f in pede(2, "tools/list")["tools"]] == ["soma"]
# varias chamadas: os nos json de uma mensagem nao podem vazar para a seguinte
for i in range(3, 200): assert pede(i, "tools/call", name="soma", arguments={"a": i, "b": -1})["content"][0]["text"] == str(i - 1)
assert pede(200, "tools/call", name="soma", arguments={"a": "1"})["isError"] is True
p.stdin.close()
assert p.wait(20) == 0
print("PASS conversa por entrada e saida padrao")
