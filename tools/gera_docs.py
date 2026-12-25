"""Gera os dados da aba Documentação com o extrator nativo do OFS."""

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "catalogo" / "documentacao.json"
DECLARATION = re.compile(
    r"^[^|]+\|(?:vein|monolith)\|([^|]+)\|([^|]+)\|(.*)\|pub=1\|L(\d+)$"
)


def intro(readme):
    if not readme.is_file():
        return ""
    paragraphs = []
    for line in readme.read_text(encoding="utf-8").splitlines()[1:]:
        if line.startswith(("##", "- ", "* ", "```", "|")):
            break
        paragraphs.append(line.strip())
    return "\n".join(paragraphs).strip()


def declarations(source):
    result = subprocess.run(
        ["ofs", "doc", str(source), "--dump"],
        check=True, capture_output=True, text=True, encoding="utf-8",
    )
    entries = []
    for row in result.stdout.splitlines():
        match = DECLARATION.fullmatch(row)
        if match:
            name, signature, summary, line = match.groups()
            entries.append([name, signature, summary, int(line)])
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checar", action="store_true")
    args = parser.parse_args()
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    docs = {}
    for pkg in sorted(registry["packages"], key=lambda pkg: pkg["name"]):
        name = pkg["name"]
        package = ROOT / "pacotes" / name
        modules = {}
        for source in sorted((package / "lib").rglob("*.ofs")):
            entries = declarations(source)
            if entries:
                modules[source.relative_to(package).as_posix()] = entries
        docs[name] = {
            "intro": intro(package / "README.md"),
            "modules": modules,
        }
        example = package / "exemplos" / "uso.ofs"
        if example.is_file():
            docs[name]["example"] = example.read_text(encoding="utf-8").strip()
    generated = json.dumps(docs, ensure_ascii=False, separators=(",", ":")) + "\n"
    if args.checar:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != generated:
            parser.exit(1, "Documentação desatualizada. Rode python3 tools/gera_docs.py.\n")
    else:
        OUTPUT.write_text(generated, encoding="utf-8")
    print(f"Documentação de {len(docs)} bibliotecas.")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.stderr or str(error)) from error
