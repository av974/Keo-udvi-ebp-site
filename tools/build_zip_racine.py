"""Refait la compétence KEO avec SKILL.md au premier niveau du ZIP (demandé par Gemini et Perplexity).
Usage : python3 tools/build_zip_racine.py keo-skill-competence-skills.zip"""
import sys,zipfile
from pathlib import Path
R=Path(__file__).resolve().parent.parent/'installer'
D='keo-udvi-ebp/'
with zipfile.ZipFile(sys.argv[1]) as a,zipfile.ZipFile(R/'KEO-competence-gemini-perplexity.zip','w',zipfile.ZIP_DEFLATED) as b:
    for n in sorted(x for x in a.namelist() if not x.endswith('/')):
        assert n.startswith(D),n
        i=zipfile.ZipInfo(n[len(D):],(2026,12,29,0,0,0)); i.compress_type=zipfile.ZIP_DEFLATED; i.external_attr=0o644<<16
        b.writestr(i,a.read(n))
