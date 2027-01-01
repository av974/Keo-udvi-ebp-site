"""Génère tester/ia.js : consignes par IA pour la campagne, d'après ESSAI (build_installer.py) et les registres de campagne."""
import json,re
from hashlib import sha256
from pathlib import Path
from build_installer import ESSAI
from campagnes import IA,AVANT
R=Path(__file__).resolve().parent.parent/'tester'
assert sorted(n for n,_,_ in IA)==sorted(ESSAI)
def phrase(t): return t[0].upper()+t[1:]
js='// Fichier généré par tools/build_tester.py : ne pas modifier à la main.\nconst IA = '+json.dumps([{'nom':n,'voie':v,'deja':d,'essai':phrase(ESSAI[n]),'avant':AVANT[n]} for n,v,d in IA],ensure_ascii=False,indent=1)+';\n'
(R/'ia.js').write_text(js,encoding='utf8')
p=R/'index.html';h=p.read_text(encoding='utf8')
for f in('ia.js','tester.js','tester.css'): h=re.sub(rf'"{re.escape(f)}(\?v=\w+)?"',f'"{f}?v={sha256((R/f).read_bytes()).hexdigest()[:6]}"',h)
h=re.sub(r'(name="keo-page" content=")\w*',r'\1',h,count=1)
h=h.replace('name="keo-page" content="','name="keo-page" content="'+sha256(h.encode()).hexdigest()[:12],1)
p.write_text(h,encoding='utf8');print(len(IA),'IA dans la campagne')
