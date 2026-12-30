"""Génère installer/index.html à partir des trois textes de installer/ et de la liste ci-dessous."""
from html import escape
from pathlib import Path
R=Path(__file__).resolve().parent.parent/'installer'
T={k:(R/f).read_text(encoding='utf8') for k,f in(('bloc','instructions-keo.txt'),('court','instructions-keo-court.txt'),('prompt','prompt-activation.txt'))}
MCP='https://keo-fiches.vercel.app/mcp'
MCP2='https://keo-knowledge-bridge.lovable.app/mcp'
SKILL='https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/main/keo-skill-competence-skills.zip'
AV="Chemin relevé le 11/12/2026, à confirmer dans votre application."
# nom, étapes, texte à copier, source (url, libellé) ou réserve
A=[
('ChatGPT',["Instructions : Paramètres → Personnalisation → Instructions personnalisées. Remplacez l’ancien texte KEO. Offre gratuite ou Go : prenez le texte court.","Connecteur : chatgpt.com/plugins, puis « Create custom MCP server ». Selon le compte, l’accès passe plutôt par Paramètres → Apps → Paramètres avancés → Mode développeur.","Collez l’adresse MCP. Authentification : aucune.","Connecteur KEO déjà présent : actualisez-le, ou supprimez-le puis recréez-le."],"L’accès dépend de l’offre et change souvent.",('https://developers.openai.com/api/docs/guides/developer-mode.md','Documentation OpenAI')),
('Claude',["Instructions : Paramètres → Votre Claude → Instructions.","Connecteur : Personnaliser → Connecteurs → Ajouter un connecteur personnalisé. Collez l’adresse MCP.","L’offre gratuite est limitée à un seul connecteur personnalisé.","Compétence, si votre compte l’accepte : importez le fichier ZIP de la compétence KEO."],"",('https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp','Aide Claude')),
('Gemini',["Instructions : Paramètres → Contexte personnel → Vos instructions pour Gemini → Ajouter.","Connecteur : dans Gemini sur le web, ajoutez une application personnalisée avec l’adresse MCP. L’historique doit être activé."],"Selon Google, les applications personnalisées ne sont proposées qu’en anglais. Une source tierce les réserve aux offres payantes.",('https://support.google.com/gemini/answer/17209137','Aide Google')),
('Perplexity',["Instructions : Avatar → Tous les paramètres → Personnalisation → Instructions personnalisées.","Connecteur : page Plugins → Ajouter → Connecteur MCP. Collez l’adresse MCP."],"Des guides tiers réservent les connecteurs personnalisés aux offres payantes.",('https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors.html','Aide Perplexity')),
('Grok',["Connecteur : grok.com/connectors → Nouveau connecteur → Personnalisé. Collez l’adresse MCP.","Instructions : si Grok affiche un champ d’instructions personnalisées, collez-y le texte KEO."],"Le champ d’instructions reste à confirmer.",('https://docs.x.ai/grok/connectors','Documentation xAI')),
('Mistral',["Instructions : Contexte → Instructions.","Connecteur : Connecteurs → Ajouter un connecteur → Connecteur MCP personnalisé. Nom : KEO. Collez l’adresse MCP.","Activez KEO dans la conversation."],"",('https://help.mistral.ai/en/articles/393572-configuring-a-custom-connector','Aide Mistral')),
('Manus',["Connecteur : Connecteurs → Créer → Ajouter un MCP par URL. Nom : KEO. Collez l’adresse MCP.","Collez ensuite le prompt d’activation dans la tâche."],"Aucun champ d’instructions permanent repéré.",('https://manus.im/features/connectors','Page Manus')),
('Notion AI',["Agent personnalisé : collez le texte KEO dans Instructions.","Connecteur : Outils et accès → Ajouter un serveur MCP personnalisé. Collez l’adresse MCP."],"L’administrateur doit autoriser les serveurs personnalisés. Offre professionnelle demandée dans certains cas.",('https://www.notion.com/help/mcp-connections-for-custom-agents','Aide Notion')),
('Microsoft Copilot',["Microsoft 365 Copilot : … → Paramètres → Personnalisation → Instructions personnalisées.","Copilot Studio : onglet Outils de l’agent → Ajouter un serveur MCP. Collez l’adresse MCP."],"Le connecteur concerne Copilot Studio.",('https://learn.microsoft.com/microsoft-copilot-studio/mcp-add-existing-server-to-agent','Documentation Microsoft')),
('Lovable',["Instructions : instructions du projet ou fichier Knowledge.","Connecteur : Connecteurs → Ajouter → Serveur MCP. Collez l’adresse MCP."],"",('https://docs.lovable.dev/integrations/custom-mcp','Documentation Lovable')),
]
B=[
('Kagi Assistant',["Paramètres → Instructions personnalisées, ou assistant personnalisé.","Remplacez l’ancien texte KEO, puis enregistrez."],"Aucun connecteur MCP trouvé dans Kagi Assistant."),
('Proton Lumo',["Paramètres → Personnalisation : collez le texte KEO. S’il est trop long, prenez le texte court.","Autre possibilité : Outils → Lumos personnalisés."],"",('https://proton.me/fr/support/custom-lumos','Aide Proton')),
('Dola',["Ajoutez la compétence KEO (fichier ZIP). Remplacez l’ancienne version V15.9.0."],"Fonction bêta. "+AV),
('Venice AI',["Paramètres du chat → System Prompt : collez le texte KEO."],"L’enregistrement peut demander l’offre Pro. "+AV),
('DeepSeek',["Si l’application affiche un champ de personnalisation, collez-y le texte KEO. Sinon, collez-le au début de la conversation."],AV),
('Qwen',["Si l’application affiche des instructions personnalisées, collez-y le texte KEO. Sinon, collez-le au début de la conversation."],AV),
('NotebookLM / Gemini Notebook',["Ajoutez le maître KEO comme source.","Configurer le chat → Instructions personnalisées : collez le texte KEO."],AV),
('Merlin',["Créez un bot ou un projet et collez le texte KEO dans son rôle."],AV),
('Monica',["Créez un bot et collez le texte KEO dans Prompt."],AV),
('Poe',["Créer → Prompt bot → Prompt : collez le texte KEO."],AV),
('Accio Work',["Créez un agent et collez le texte KEO dans Instructions."],AV),
('Skywork',["Créez un agent et collez le texte KEO dans le prompt système."],"Source secondaire seulement. "+AV),
('Alice AI',["Créez un assistant et collez le texte KEO dans l’instruction système."],AV),
('Luzia',["Créez un personnage et collez le texte court."],"Longueur acceptée inconnue. "+AV),
]
C=['Meta AI','Kimi','Duck.ai','DeepAI','Zapia','Saanora','Teti','Agnes','Ask Me','Clever AI','Canva','MiniMax Code','Stein AI','Chatbox','Leo AI','Vibe Code']
def btn(k,l): return f'<button type="button" class="btn" data-copy="{k}">{l}</button>'
def fiche(e,m):
    n,s,r=e[:3]; src=e[3] if len(e)>3 else None
    x=''.join(f'<li>{escape(i)}</li>' for i in s)
    b=btn('bloc','Copier le texte KEO')+(btn('court','Copier le texte court') if n in('ChatGPT','Proton Lumo','Luzia') else '')+(btn('mcp','Copier l’adresse MCP') if m else '')
    if n in('Claude','Dola'): b+=f'<a class="btn alt" href="{SKILL}">Télécharger la compétence KEO (ZIP)</a>'
    if n.startswith('NotebookLM'): b+='<a class="btn alt" href="https://raw.githubusercontent.com/av974/Keo-udvi-ebp/main/keo-udvi-ebp.md">Ouvrir le maître KEO</a>'
    q=(f'<p class="note">{escape(r)}</p>' if r else '')+(f'<p class="note">Source, consultée le 22/12/2026 : <a href="{src[0]}" rel="noopener">{src[1]}</a></p>' if src else '')
    return f'<details><summary>{escape(n)}</summary><ol>{x}</ol>{b}{q}</details>'
h=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Installer KEO dans votre IA</title><meta name="description" content="Installer KEO-UDVI-EBP V15.9.2 dans ChatGPT, Claude, Gemini, Perplexity, Grok, Mistral, Kagi, Lumo et d’autres IA.">
<style>body{{overflow-wrap:anywhere;font:1.1rem/1.6 system-ui;margin:auto;max-width:42rem;padding:1.3rem;background:#f1f8f6;color:#102f36}}a{{color:#005754}}h1,h2{{line-height:1.2}}h2{{margin-top:2rem}}.btn{{font:inherit;display:block;box-sizing:border-box;width:100%;background:#005754;color:white;padding:.8rem;text-align:center;border:2px solid #005754;border-radius:.6rem;margin-top:.7rem;cursor:pointer;text-decoration:none}}.alt{{background:white;color:#005754}}:focus-visible{{outline:4px solid #c75c00;outline-offset:3px}}details{{background:white;border:1px solid #b9d3ce;border-radius:.6rem;padding:0 1rem;margin:.6rem 0}}details[open]{{padding-bottom:1rem}}summary{{cursor:pointer;padding:.8rem 0;font-weight:650}}.box{{background:white;border:2px solid #005754;border-radius:.6rem;padding:0 1.1rem 1.1rem}}.note{{font-size:.95rem;margin-bottom:0}}aside{{background:white;border-left:5px solid #bd5600;padding:1rem;margin:1.5rem 0}}#etat{{position:fixed;left:1rem;right:1rem;bottom:1rem;background:#102f36;color:white;padding:.8rem;border-radius:.6rem;text-align:center}}#etat:empty{{display:none}}textarea{{width:100%;box-sizing:border-box;height:9rem;font:.85rem/1.4 monospace}}</style></head><body><main>
<a href="../">Accueil KEO</a><h1>Installer KEO dans votre IA</h1>
<p>Version V15.9.2-FINALE. Ouvrez la fiche de votre IA et suivez ses étapes. L’installation se fait dans votre compte : personne ne peut la faire à distance pour vous.</p>
<section class="box"><h2>Le plus simple, pour toutes les IA</h2><p>Ouvrez une nouvelle conversation, collez ce prompt et envoyez-le. L’activation vaut pour cette conversation.</p>{btn('prompt','Copier le prompt d’activation')}<p class="note">Prompt V15.9.2 du 29/12/2026. Si l’IA répond « activation échouée », recommencez en joignant le <a href="https://raw.githubusercontent.com/av974/Keo-udvi-ebp/main/keo-udvi-ebp.md">fichier maître</a>. Si vous avez ajouté un connecteur KEO, vérifiez qu’il est activé dans cette conversation avant d’envoyer.</p></section>
<aside><strong>En cas de détresse ou de danger, appelez directement les secours de votre pays.</strong> KEO n’est pas un service d’urgence et n’a pas de validation clinique. Ne mettez aucune donnée personnelle ou de santé dans une IA.</aside>
<h2>1. IA avec connecteur KEO possible</h2><p>Le texte KEO donne la méthode. Le connecteur permet à l’IA de lire les fiches. Il est en lecture seule et sans mot de passe.</p><p>Adresse MCP : <strong>{MCP}</strong></p><p class="note">Vous avez déjà ajouté l’ancienne adresse ({MCP2}) ? Elle marche toujours. N’activez qu’un seul connecteur KEO par conversation.</p>{''.join(fiche(e,1) for e in A)}
<h2>2. IA avec texte ou compétence</h2><p>Le texte reste enregistré dans l’IA, l’assistant ou le projet choisi.</p>{''.join(fiche(e,0) for e in B)}
<h2>3. IA sans réglage permanent confirmé</h2><p>{escape(', '.join(C))}.</p><p>Collez le prompt d’activation au début de chaque nouvelle conversation. S’il est refusé parce qu’il est trop long, collez le texte KEO. Si votre application propose un champ « instructions », vous pouvez y mettre ce texte.</p>{btn('prompt','Copier le prompt d’activation')}{btn('bloc','Copier le texte KEO')}
<h2>Vérifier que c’est installé</h2><ol><li>Ouvrez une nouvelle conversation.</li><li>Écrivez : <strong>KEO:STATUT</strong></li><li>L’IA doit annoncer la V15.9.2 et dire ce qu’elle n’a pas pu vérifier.</li><li>Avec un connecteur, demandez : « Appelle keo_status et montre sa réponse. »</li></ol><p>Une IA qui dit « activé » sans montrer de résultat n’a rien prouvé.</p>
<h2>Les textes</h2><p>Si la copie ne marche pas, sélectionnez le texte ici.</p>
<details><summary>Prompt d’activation</summary><textarea id="prompt" readonly aria-label="Prompt d’activation">{escape(T['prompt'])}</textarea></details><details><summary>Texte KEO ({len(T['bloc'].strip())} caractères)</summary><textarea id="bloc" readonly aria-label="Texte KEO">{escape(T['bloc'])}</textarea></details><details><summary>Texte court ({len(T['court'].strip())} caractères)</summary><textarea id="court" readonly aria-label="Texte court">{escape(T['court'])}</textarea></details><details><summary>Adresse MCP</summary><textarea id="mcp" readonly aria-label="Adresse MCP">{MCP}</textarea><p class="note">Adresse de secours : {MCP2}</p></details>
<p><a href="../mentions-legales/">Mentions légales et confidentialité</a></p>
<p id="etat" role="status" aria-live="polite"></p></main>
<script>let t;const e=document.getElementById('etat');document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{{const a=document.getElementById(b.dataset.copy);let ok=true;try{{await navigator.clipboard.writeText(a.value.trim())}}catch(x){{ok=false}}if(!ok){{a.closest('details').open=true;a.focus();a.select()}}e.textContent=ok?'Copié. Collez-le maintenant dans votre IA.':'Copie bloquée : le texte est sélectionné, copiez-le à la main.';clearTimeout(t);t=setTimeout(()=>e.textContent='',5000)}}));</script></body></html>
'''
(R/'index.html').write_text(h,encoding='utf8'); print(len(A)+len(B)+len(C),'IA')
