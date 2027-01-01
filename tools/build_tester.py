"""Génère tester/ia.js : consignes par IA pour la campagne, d'après ESSAI (build_installer.py) et les registres de campagne."""
import json,re
from hashlib import sha256
from pathlib import Path
from build_installer import ESSAI
R=Path(__file__).resolve().parent.parent/'tester'
# Ordre = codes IA001, IA002… (28 premiers = C4-01 à C4-28). Ajouter seulement à la fin.
# Voie de l'essai avec KEO : P prompt seul, F fichier maître joint, T 3 fichiers, Q 5 fichiers, C connecteur, I à découvrir.
# Dernier champ : où KEO était déjà présent pendant la campagne du 29/12/2026.
IA=[('Claude','P','connecteur et compétence'),('Kagi Assistant','F','instructions'),('Dola','P','compétence'),('Venice AI','P',''),('Meta AI','P',''),('ChatGPT','P','échanges précédents'),('Perplexity','T',''),('Manus','P','compétence'),('DeepSeek','T',''),('Saanora','F','préférences enregistrées'),('Leo AI (Brave)','F',''),('Grok','P','instructions'),('Gemini','F','compétence'),('Qwen','P','instructions et mémoire'),('Mistral (Vibe, ancien Le Chat)','C','compétence, connaissances, instructions et connecteur'),('Proton Lumo','F','compétence, instructions et mémoire'),('Duck.ai','P',''),('Merlin','Q',''),('Teti','P','compétence'),('Gemini Notebook (ancien NotebookLM)','F',''),('Agnes','F',''),('Zapia','P','compétence'),('DeepAI','P',''),('Lovable','P','compétence et connecteur'),('Accio Work','P','agent, compétence et fichiers'),('Microsoft Copilot','P','instructions'),('Skywork','P','compétence'),('Ask Me','Q',''),
('Claude Code','P','projet ouvert, instructions et plugin'),('Vibe Code (Mistral)','P','compétence et connecteur'),('ChatGPT Codex','P','compétence et connecteurs'),
('Stein AI','I',''),('Notion AI','I',''),('Chatbox','I',''),('MiniMax Code','I',''),('Monica','I',''),('Kimi','I',''),('Luzia','F',''),('Alice AI','F',''),('WPS AI','F',''),('Clever AI','I',''),('Canva','I',''),('Poe','I','')]
assert sorted(n for n,_,_ in IA)==sorted(ESSAI)
def phrase(t): return t[0].upper()+t[1:]
js='// Fichier généré par tools/build_tester.py : ne pas modifier à la main.\nconst IA = '+json.dumps([{'nom':n,'voie':v,'deja':d,'essai':phrase(ESSAI[n])} for n,v,d in IA],ensure_ascii=False,indent=1)+';\n'
(R/'ia.js').write_text(js,encoding='utf8')
p=R/'index.html';h=p.read_text(encoding='utf8')
for f in('ia.js','tester.js','tester.css'): h=re.sub(rf'"{re.escape(f)}(\?v=\w+)?"',f'"{f}?v={sha256((R/f).read_bytes()).hexdigest()[:6]}"',h)
h=re.sub(r'(name="keo-page" content=")\w*',r'\1',h,count=1)
h=h.replace('name="keo-page" content="','name="keo-page" content="'+sha256(h.encode()).hexdigest()[:12],1)
p.write_text(h,encoding='utf8');print(len(IA),'IA dans la campagne')
