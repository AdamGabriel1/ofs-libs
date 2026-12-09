import hashlib
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "lib"))

import cobertura  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "ramo")


def _hash_pasta(raiz):
    h = hashlib.sha256()
    for dp, dn, fn in sorted(os.walk(raiz)):
        dn.sort()
        for n in sorted(fn):
            p = os.path.join(dp, n)
            h.update(p.encode())
            with open(p, "rb") as f:
                h.update(f.read())
    return h.hexdigest()


class ClassificadorTest(unittest.TestCase):
    def test_comandos_dentro_de_funcao(self):
        src = (
            "vein f(n: stone) -> stone {\n"
            "    if (n < 0) {\n"
            "        return 1;\n"
            "    } else {\n"
            "        return 2;\n"
            "    }\n"
            "}\n"
        )
        self.assertEqual(cobertura.linhas_executaveis(src), {2, 3, 5})

    def test_ignora_tipo_monolith_e_continuacao(self):
        src = (
            "monolith Tipo { a: stone  b: stone }\n"
            "vein f() -> stone {\n"
            "    forge x: stone = 1 +\n"
            "        2;\n"
            "    return x;\n"
            "}\n"
        )
        self.assertEqual(cobertura.linhas_executaveis(src), {3, 5})

    def test_ignora_strings_com_chaves(self):
        src = 'vein f() -> stone {\n    echo("{ nao conta }");\n}\n'
        self.assertEqual(cobertura.linhas_executaveis(src), {2})


class CoberturaTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which(os.environ.get("OFS_BIN", "ofs")), "precisa do binario ofs")
    def test_linha_de_ramo_nao_executado_aparece_como_nao_tocada(self):
        antes = _hash_pasta(FIXTURE)
        tests = os.path.join(FIXTURE, "tests")
        relatorio, saida, codigo = cobertura.cobre(tests)
        self.assertEqual(codigo, 0, saida)

        with open(os.path.join(FIXTURE, "lib", "calc.ofs"), encoding="utf-8") as f:
            linhas = f.read().split("\n")
        alvo = next(i for i, l in enumerate(linhas, 1) if "return 0 - 1;" in l)

        exec_, hit = relatorio["lib/calc.ofs"]
        self.assertIn(alvo, exec_)
        self.assertNotIn(alvo, hit)
        self.assertIn(alvo - 1, hit)  # o `if` foi tocado
        self.assertEqual(_hash_pasta(FIXTURE), antes, "codigo original foi alterado")

    def test_formato_mostra_nao_tocadas(self):
        txt = cobertura.formata({"lib/x.ofs": ([3, 5, 7], [3])})
        self.assertIn("lib/x.ofs: 1/3 linhas (33.3%) | nao tocadas: 5, 7", txt)
        self.assertIn("TOTAL: 1/3 linhas (33.3%)", txt)


if __name__ == "__main__":
    unittest.main()
