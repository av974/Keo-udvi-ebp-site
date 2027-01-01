"""Fabrique installer/KEO-TOUT-EN-UN_V15.9.2.zip : tout KEO pour toutes les IA.
Usage : python3 tools/build_total.py DOSSIER_DES_ZIP_DU_PACK   (puis relancer build_installer.py)"""
import re,sys,zipfile,runpy
from pathlib import Path
D=Path(sys.argv[1]); T=Path(__file__).resolve().parent
g=runpy.run_path(str(T/'build_installer.py')); R=g['R']; MCP,MCP2=g['MCP'],g['MCP2']
C='2-COMPETENCES-ET-PLUGINS/'
COMP,GEM,PLUG,PMCP=(C+x for x in('Competence-KEO.zip','Competence-KEO_Gemini-et-Perplexity.zip','Plugin-KEO-complet_Claude.zip','Plugin-KEO-MCP_ChatGPT-et-Codex.zip'))
f={}
for e in('md','txt','pdf'): f[f'1-PROMPT-MAITRE/keo-udvi-ebp.{e}']=(R/f'parties/KEO-complet.{e}').read_bytes()
for a,b in(('prompt-activation.txt','1-Prompt-activation.txt'),('textes/1-reglages.txt','2-Texte-1_reglages.txt'),('textes/2-projet-ou-agent.txt','3-Texte-2_projet-ou-agent.txt'),('prompt-lecture-complete.txt','4-Message-pour-plusieurs-fichiers.txt'),('textes/3-memoire.txt','5-Message-pour-la-memoire.txt'),('textes/4-essentiel.txt','6-Texte-essentiel.txt'),('textes/7-workflow.txt','7-Message-workflow.txt'),('textes/6-agent-systeme.txt','8-Texte-systeme-agent.txt')): f['3-TEXTES-A-COLLER/'+b]=(R/a).read_bytes()
for a,b in(('keo-skill-competence-skills.zip',COMP),('keo-plugins-briques-plugins.zip',PLUG),('KEO-Plugin-MCP.zip',PMCP),('keo-agent-orchestration-workflows-agents.zip',C+'Agents-et-workflows.zip'),
 ('keo-custom-instructions-instructions-personnalisees.zip',C+'Instructions-personnalisees_36-plateformes.zip'),('keo-memoire-knowledge-connaissances.zip',C+'Connaissances.zip'),
 ('KEO-Kit-MCP.zip','5-CONNEXION-MCP-ET-A2A/Kit-MCP_ordinateur.zip'),('KEO-Local.mcpb','5-CONNEXION-MCP-ET-A2A/KEO-Local_Claude-Desktop.mcpb'),('KEO-UDVI-EBP_maitre-master.zip','1-PROMPT-MAITRE/Dossier-du-prompt-maitre.zip')): f[b]=(D/a).read_bytes()
for x in sorted((R/'textes').glob('role-*')): f['3-TEXTES-A-COLLER/Roles-workflow/'+x.name]=x.read_bytes()
f[GEM]=(R/'KEO-competence-gemini-perplexity.zip').read_bytes()
for x in sorted((R/'parties').glob('KEO-[123]*')): f[f'4-DOCUMENT-EN-PLUSIEURS-FICHIERS/{"5" if re.match(r"KEO-[23][ab]",x.name) else "3"}-fichiers/{x.name}']=x.read_bytes()
for x in sorted((R/'parties').glob('KEO-1-*')): f[f'4-DOCUMENT-EN-PLUSIEURS-FICHIERS/5-fichiers/{x.name}']=x.read_bytes()
f['5-CONNEXION-MCP-ET-A2A/LISEZ-MOI.txt']=f'''CONNEXION KEO

MCP : l'IA lit les fiches KEO en ligne. Gratuit, lecture seule, sans mot de passe.
Adresse : {MCP}
Adresse de secours : {MCP2}
Gardez une seule connexion KEO. Un plugin KEO contient déjà la connexion.
Pour vérifier, demandez à l'IA : « Appelle keo_status et montre sa réponse. »

A2A : relie KEO à un autre agent. Service pilote.
Il faut un ordinateur et une clé, à demander à keo.manicotti012@passinbox.com
La passerelle est dans le plugin complet. Elle ne marche pas sur téléphone.
État de l'agent : https://keo-udvi-ebp-a2a.onrender.com/health

N'envoyez aucune donnée personnelle ou de santé par MCP ou A2A.
'''.encode()
# Quel fichier de ce ZIP pour quelle IA
DOC='1-PROMPT-MAITRE/keo-udvi-ebp'; T3='4-DOCUMENT-EN-PLUSIEURS-FICHIERS/3-fichiers/'; T5='4-DOCUMENT-EN-PLUSIEURS-FICHIERS/5-fichiers/'
PRE={'Claude':[PLUG,'ou '+COMP],'ChatGPT':[PMCP+' (si le choix apparaît)'],'Gemini':[DOC+'.md',GEM],'Perplexity':[T3,GEM],
'Lovable':[COMP],'Manus':[COMP],'Proton Lumo':[DOC+'.md',COMP],'Accio Work':[COMP],'Dola':[COMP],'Vibe Code (Mistral)':[COMP+' (à décompresser)'],'Claude Code':[PLUG],'ChatGPT Codex':[PMCP],
'Kagi Assistant':[DOC+'.md'],'Gemini Notebook (ancien NotebookLM)':[DOC+'.md'],'Saanora':[DOC+'.md'],'Agnes':[DOC+'.md'],'Leo AI (Brave)':[DOC+'.pdf'],'Poe':[DOC+'.pdf'],'Kimi':[DOC+'.pdf'],
'DeepSeek':[T3+' (format TXT)'],'Ask Me':[T5],'Merlin':[T5],'Duck.ai':[T5+' (format PDF), si la lecture est partielle']}
def texte(s):
    k,v=s.split('|',1); l,q=g['LIEU'][k]
    return (f'{l} : ' if l else '')+v+(f' À mettre : {q}.' if q and not v.startswith('Dans le terminal') else '')
def fiche(n,et,note,src,niv):
    et=[texte(x) for x in g['tri'](n,et)]
    if g['VOIE'][n] in 'TQ': et=[x.replace('le document KEO','les fichiers KEO du dossier 4') if x.startswith('Projet') else x for x in et]
    pre=PRE.get(n,[]); multi=any(x.startswith((T3,T5)) and 'si la' not in x for x in pre); tout=' '.join(et)+note
    vk={k for k,_ in g['VU'].get(n,[])}
    if 'C' in vk and COMP not in pre and n not in('Claude','ChatGPT Codex'): pre=pre+[COMP]
    tx=['3-TEXTES-A-COLLER/'+('4-Message-pour-plusieurs-fichiers.txt' if multi else '1-Prompt-activation.txt')]
    for a,b in(('le texte 1','2-Texte-1_reglages'),('le texte 2','3-Texte-2_projet-ou-agent'),('texte essentiel','6-Texte-essentiel')):
        if a in tout: tx.append(f'3-TEXTES-A-COLLER/{b}.txt')
    if 'R' in vk and not any('reglages' in x for x in tx): tx.append('3-TEXTES-A-COLLER/2-Texte-1_reglages.txt')
    if 'M' in vk: tx.append('3-TEXTES-A-COLLER/5-Message-pour-la-memoire.txt')
    if ('document KEO' in tout or ('F' in vk and g['VOIE'][n] not in 'TQ')) and not any(x.startswith(DOC) for x in pre): tx.append(DOC+'.md')
    envoi=['Ouvrez une nouvelle conversation.']+(['Collez le message et joignez le premier fichier.','Attendez la réponse, puis envoyez le fichier suivant, un seul par message.'] if multi else ['Collez le prompt d’activation'+(', joignez le document KEO (keo-udvi-ebp)' if any(x.startswith(DOC) for x in pre) else '')+', et envoyez.'])
    l=[n.upper(),'='*len(n),'','À PRENDRE DANS CE ZIP',]+['- '+x for x in tx+pre]
    l+=['','POUR UNE CONVERSATION']+[f'{i}. {x}' for i,x in enumerate(envoi,1)]
    if et: l+=['','POUR GARDER KEO (commencez par le numéro 1, pas besoin de tous)' if len(et)>1 and n!='Claude Code' else 'POUR L’INSTALLER']+[f'{i}. {x}' for i,x in enumerate(et,1)]
    if any('adresse MCP' in x for x in et): l+=['','Adresse MCP : '+MCP]
    if note: l+=['','À SAVOIR',note]
    if n in g['OFFRE']: l+=['','Gratuit : '+g['OFFRE'][n][0],'Payant : '+g['OFFRE'][n][1]]
    v=[(k,d) for k,d in g['VU'].get(n,[]) if k not in g['OFF'].get(n,())]
    if v: l+=['','FONCTIONS VUES DANS NOS CAMPAGNES','(selon les rapports et les réponses de l’IA ; chemin du menu non documenté)']+['- '+g['LIEU'][k][0]+f' : vu le {d}.'+(f" Cherchez {g['CHERCHER'][k]}. À mettre : {g['PARTS'][g['VOIE'][n]] if k=='F' and g['VOIE'][n] in 'TQ' else g['LIEU'][k][1]}." if k!='S' else ' Rien à installer : collez le prompt d’activation.') for k,d in v]
    elif n in g['RIEN']: l+=['','FONCTIONS VUES DANS NOS CAMPAGNES',g['RIEN'][n]]
    l+=['','DANS NOS ESSAIS','Dernière campagne : '+g['ESSAI'][n]]+[f'{d} : {x}.' for d,x in g['AVANT'][n]]+['','SOURCE',(g['NIV'][niv] if niv else 'Aucune étape officielle confirmée')+'.']+[f'- {t} : {u}' for u,t in src]
    return '\n'.join(l)+'\n'
FI=[(e[0],fiche(*e)) for e in g['A']+g['B']]+[(n,fiche(n,[],t,x,v)) for n,t,x,v in g['C']]+[(n,fiche(n,[],'',[],'')) for n in g['D']]
FI.sort(key=lambda x:x[0].lower())
for n,t in FI: f['6-FICHES-PAR-IA/'+re.sub(r'[^A-Za-z0-9]+','-',n).strip('-')+'.txt']=t.encode()
f['0-LISEZ-MOI.txt']=(f'''KEO-UDVI-EBP V15.9.2-FINALE : TOUT EN UN
Tout KEO, pour {len(FI)} IA.

COMMENT FAIRE
1. Décompressez ce ZIP une seule fois. Laissez fermés les ZIP qui sont dedans, sauf si une fiche dit le contraire.
2. Ouvrez le dossier 6-FICHES-PAR-IA, puis le fichier de votre IA.
3. Prenez seulement les fichiers indiqués et suivez les étapes.
4. Dans une nouvelle conversation, écrivez KEO:STATUT. L'IA doit annoncer la V15.9.2.

N'envoyez pas ce ZIP entier à une IA : aucune ne peut l'installer d'un coup.

QUEL TEXTE, ET OÙ
Réglages de l'IA : texte 1
Projet, agent ou bot : texte 2, plus le document KEO
Mémoire : message pour la mémoire
Base de connaissances : le document KEO
Compétence ou plugin : le ZIP, sans l'ouvrir
Connecteur MCP : l'adresse du dossier 5
Workflow : message workflow, ou un rôle par agent

CE QU'IL CONTIENT
1-PROMPT-MAITRE : le document KEO complet (MD, TXT, PDF) et son dossier
2-COMPETENCES-ET-PLUGINS : compétence, plugins, agents, instructions, connaissances
3-TEXTES-A-COLLER : prompt d'activation, texte 1, texte 2, mémoire, workflow et rôles
4-DOCUMENT-EN-PLUSIEURS-FICHIERS : pour les IA qui coupent la lecture
5-CONNEXION-MCP-ET-A2A : adresses et fichiers pour ordinateur
6-FICHES-PAR-IA : une fiche par IA

LES {len(FI)} IA
'''+'\n'.join('- '+n for n,_ in FI)+'''

À SAVOIR
Fiches du 01/01/2027. Les menus des IA changent souvent. Version à jour : https://av974.github.io/Keo-udvi-ebp-site/installer/
KEO est un projet indépendant, sans validation clinique. Il ne remplace pas un professionnel et n'est pas un service d'urgence.
En cas de détresse ou de danger, appelez directement les secours de votre pays.
Ne mettez aucune donnée personnelle ou de santé dans une IA.
Licence : CC BY-NC-SA 4.0
''').encode()
Z=R/'KEO-TOUT-EN-UN_V15.9.2.zip'
for v in PRE.values():
    for x in v:
        q=re.sub(r'^ou | \(.*','',x); assert any(k==q or(q.endswith('/') and k.startswith(q)) for k in f),q
with zipfile.ZipFile(Z,'w') as z:
    for n in sorted(f):
        i=zipfile.ZipInfo('KEO-TOUT-EN-UN/'+n,(2026,12,31,0,0,0)); i.external_attr=0o644<<16; i.compress_type=zipfile.ZIP_DEFLATED; z.writestr(i,f[n])
print(len(f),'fichiers',len(FI),'fiches',Z.stat().st_size,'octets')
