#!/usr/bin/env python3
"""Génère assistant-data/fiches.json depuis keo-udvi-ebp.md (maître canonique).

Usage : python3 tools/build_assistant_data.py CHEMIN/keo-udvi-ebp.md COMMIT_SHA

Les extraits sont recopiés tels quels ; aucun titre ni ID n'est inventé.
"""
import json
import re
import sys
from pathlib import Path

src = Path(sys.argv[1])
commit = sys.argv[2]
lines = src.read_text(encoding="utf-8").split("\n")


def block(start_re, stop_re=r"^#{1,3} "):
    """Texte entre un titre (exclu) et le titre suivant, avec le n° de ligne du titre."""
    for i, line in enumerate(lines):
        if re.match(start_re, line):
            j = i + 1
            while j < len(lines) and not re.match(stop_re, lines[j]):
                j += 1
            return i + 1, "\n".join(lines[i + 1 : j]).strip()
    raise SystemExit(f"section introuvable : {start_re}")


# Noyau §1 : contenu du bloc ```text
n_line, n_body = block(r"^## §1 — NOYAU PORTABLE", r"^### Portabilité")
m = re.search(r"```text\n(.*?)\n```", n_body, re.S)
if not m:
    raise SystemExit("bloc noyau introuvable")
noyau = m.group(1)

sections = {}
for key, pat in {
    "8.1": r"^### §8\.1 — ",
    "8.3": r"^### §8\.3 — ",
}.items():
    line_no, body = block(pat)
    title = lines[line_no - 1].lstrip("# ").strip()
    sections[key] = {"title": title, "line": line_no, "text": body}

fiches = []
head = re.compile(r"^### ((?:PSY|MS)\d{3}) — (.+?) \(`(/[a-z0-9]+)`\)\s*$")
for i, line in enumerate(lines):
    h = head.match(line)
    if not h:
        continue
    j = i + 1
    while j < len(lines) and not lines[j].startswith("#"):
        j += 1
    fiches.append(
        {
            "id": h.group(1),
            "title": h.group(2),
            "command": h.group(3),
            "section": "§9",
            "line": i + 1,
            "body": "\n".join(lines[i + 1 : j]).strip(),
        }
    )

ids = [f["id"] for f in fiches]
assert len(ids) == len(set(ids)), "ID en double"
assert sum(i.startswith("PSY") for i in ids) == 30, "PSY001–PSY030 attendus"
assert sum(i.startswith("MS") for i in ids) == 60, "MS001–MS060 attendus"

out = {
    "master": {
        "repo": "av974/Keo-udvi-ebp",
        "file": "keo-udvi-ebp.md",
        "commit": commit,
        "url": f"https://github.com/av974/Keo-udvi-ebp/blob/{commit}/keo-udvi-ebp.md",
    },
    "noyau": {"section": "§1", "line": n_line, "text": noyau},
    "sections": sections,
    "fiches": fiches,
}
dest = Path(__file__).resolve().parent.parent / "assistant-data" / "fiches.json"
dest.parent.mkdir(exist_ok=True)
dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(fiches)} fiches écrites dans {dest}")
